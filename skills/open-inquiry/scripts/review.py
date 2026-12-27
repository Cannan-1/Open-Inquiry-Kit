"""Frozen inventories, review packets, receipts and verified export. No network or agent launches."""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import shutil
import tempfile
import zipfile

import claims
import journal
from routes import check_route, ensure, names, ID

SCOPE = "inquiry/scope.json"
ROLES = {"builder","critic","rebuild","recompute"}
RESERVED = {".research-journal",".git",".agents",".claude","__pycache__"}
HASH = claims.file_digest
fp = claims.fingerprint
dump = journal.canonical


def load(path):
    return json.loads(path.read_bytes())


def ref(root, rel):
    claims.require_text(rel, "file")
    p = root / rel
    ensure(p.resolve().is_relative_to(root) and p.relative_to(root).as_posix() == rel
           and not set(k.lower() for k in p.parts[len(root.parts):]) & RESERVED
           and p.resolve() == p and not p.is_symlink() and p.is_file(), "unsafe or missing file " + rel)
    return p


def match(root, patterns, label):
    result = set()
    for pat in names(patterns, label):
        ensure(not Path(pat).is_absolute() and not Path(pat).drive and ".." not in pat.split("/")
               and "\\" not in pat and pat.split("/")[0].lower() not in RESERVED, "unsafe pattern")
        found = {p.relative_to(root).as_posix() for p in root.glob(pat) if p.is_file()}
        ensure(found, f"{label} matched nothing: {pat}")
        for name in found:
            ref(root, name)
        result.update(found)
    return sorted(result)


def inventory(root):
    scope = load(ref(root, SCOPE))
    ensure(set(scope) <= {"groups","roles","context","blind_inputs","deliver","notes"},
           "unknown scope fields")
    units, by_file = {}, {}
    roles = scope.get("roles", {})
    groups = scope["groups"]
    ensure(set(roles) <= set(groups), "unrecognized review group")
    blind = scope.get("blind_inputs", {})
    paths = {SCOPE}
    for kind, patterns in sorted(groups.items()):
        ensure(ID.fullmatch(kind), "invalid group name")
        duties = names(roles.get(kind, ["critic"]), "roles")
        ensure(set(duties) <= ROLES and set(duties) & {"critic","rebuild","recompute"},
               "need a checking role for " + kind)
        if kind in ("constant","computation"):
            ensure("recompute" in duties, kind + " needs recompute")
        for filename in match(root, patterns, kind):
            ensure(filename not in by_file and filename != SCOPE, f"overlapping scope at {filename}")
            unit = "u" + fp(filename)[:16]
            ensure(unit not in units, "unit identifier collision")
            units[unit] = dict(path=filename, kind=kind, roles=duties)
            paths.add(filename)
            by_file[filename] = unit
            if "rebuild" in duties:
                prompt = blind.get(filename)
                ensure(prompt, "supply a separate blinded question for " + filename)
                paths.add(prompt)
                units[unit]["question"] = prompt
    ensure(units, "register proof units or other review files")
    ensure(set(blind) == {p for p,k in by_file.items() if "rebuild" in units[k]["roles"]},
           "blind_inputs must match rebuild tasks")
    ensure(not set(blind.values()).intersection(by_file), "blind prompt cannot be a reviewed solution")
    context = match(root, scope.get("context", []), "context")
    exports = match(root, scope.get("deliver", []), "deliver")
    ensure(set(exports) <= by_file.keys(), "unreviewed export")
    ensure(not set(blind.values()).intersection({SCOPE,claims.GRAPH}),
           "a blind prompt cannot be the scope or graph")
    paths.update(context)
    if (root/claims.GRAPH).exists():
        paths.add(claims.GRAPH)
    files = {p: HASH(ref(root,p)) for p in sorted(paths)}
    for key, u in units.items():
        u["sha256"] = files[u["path"]]
        u["bytes"] = (root/u["path"]).stat().st_size
    return dict(files=files, units=units, context=context, deliver=exports)


def mapping(root, inv):
    """Map proof files to declarations, accepted independent bases and missing links separately."""
    graph = root/claims.GRAPH
    linked, signed, required = set(), set(), set()
    graph_ok, warning = False, None
    if graph.is_file():
        data = load(graph)
        required.update(data.get("presentation", []))
        try:
            with redirect_stdout(io.StringIO()):
                target, _, _ = claims.snapshot(root)
                if (root/".research-journal/records").is_dir():
                    journal.check_live_target(root, target, data)
            graph_ok = True
        except (ValueError, TypeError, KeyError, OSError) as error:
            warning = str(error)
        rows = claims.route_analysis(root)[1] if claims.graph_version(data)==3 and graph_ok else {}
        for n in data["claims"]:
            paths = n.get("proofs", [n])
            linked.update(n.get("notes", []))
            for p in paths:
                evidence = p.get("evidence", [])
                linked.update(evidence)
                if n["status"] in claims.DECIDED:
                    required.update(evidence)
                if (graph_ok and n["audit"] == "INDEPENDENT" and n["status"] in claims.DECIDED
                        and (("proofs" in n and rows[n["id"]][p["id"]]["valid"])
                             or ("proofs" not in n and data.get("schema")==2 and n.get("review")))):
                    signed.update(evidence)
    out = {}
    for kind in sorted({u["kind"] for u in inv["units"].values()}):
        files = {u["path"] for u in inv["units"].values() if u["kind"]==kind}
        out[kind] = dict(total=len(files), unmapped=sorted(files-linked),
                         linked_without_independent_basis=sorted((files & linked)-signed),
                         in_independent_bases=len(files & signed))
    outside = sorted(required - {u["path"] for u in inv["units"].values()})
    return dict(graph="OK" if graph_ok else warning or "absent", groups=out,
                outside_review=outside)


def folder(root, tag):
    ensure(ID.fullmatch(tag) and len(tag) <= 50, "invalid round name")
    base = root/".research-journal"/"audits"/tag
    ensure(base.resolve()==base, "use a regular local audit directory")
    return base


def seal(base, name, value):
    path = base/(name+".json")
    ensure(not path.exists(), "already frozen: " + name)
    journal.immutable(path, dump(dict(data=value, digest=fp(value))))


def sealed(base, name):
    p = base/(name+".json")
    ensure(p.is_file(), "missing " + name + " for round " + base.name)
    record = load(p)
    ensure(record["digest"] == fp(record["data"]), "damaged " + name)
    return record["data"]


def guard(root):
    jd = root/".research-journal"
    if jd.is_dir():
        r, key, _, skipped = journal.inspect_records(jd)
        ensure(not skipped, journal.PENDING_STATE)
        if r:
            ensure((jd/"STATE.md").read_bytes() == journal.index_bytes(r,key), "restore index first")
        return r


def require_review_state(root):
    """Keep a recorded graph mandatory. Leave status and recovery available."""
    check_route(root, "packets")
    previous = guard(root)
    if previous and not (root / claims.GRAPH).is_file():
        # Older journal records may only identify the graph in their evidence list.
        tracked = previous.get("graph_schema") or any(
            item["path"] == claims.GRAPH for item in previous["evidence"])
        ensure(not tracked, "previously recorded claims.json is missing. "
               "Reconcile the archived graph and working files before review or release.")


def freeze(root, tag):
    base = folder(root, tag)
    with journal.locked(root, True) as jd:
        require_review_state(root)
        ensure(not base.exists(), "use a new round")
        inv = inventory(root)
        for p,h in inv["files"].items():
            raw = ref(root,p).read_bytes()
            ensure(journal.digest(raw)==h, "file changed while freezing " + p)
            journal.store_object(jd/"objects"/h, h, raw)
        ensure(inv == inventory(root), "inventory changed during freeze")
        base.mkdir(parents=True)
        seal(base, "freeze", dict(round=tag, inventory=inv))
    return dict(round=tag, count=len(inv["units"]), files=len(inv["files"]), digest=fp(inv))


def frozen(root, tag):
    base = folder(root,tag)
    record = sealed(base,"freeze")
    ensure(record["round"] == tag, "wrong round")
    inv = record["inventory"]
    for h in set(inv["files"].values()):
        ensure(journal.is_valid_hex64(h) and HASH(root/".research-journal/objects"/h)==h, "damaged frozen source")
    return inv


def check_live(root, inv):
    current = inventory(root)
    if inv != current:
        a,b = inv["files"],current["files"]
        diff = sorted(p for p in a.keys() | b.keys() if a.get(p)!=b.get(p))
        raise ValueError("changed inventory, start new round: "+", ".join(diff[:15]))


def packet_file(dest, rel, content):
    p = dest/rel
    ensure(p.resolve().is_relative_to(dest.resolve()), "packet path escape")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(content)


def plan(root, tag, agents):
    """One role per isolated context. Greedy by input length within each role."""
    with journal.locked(root,True) as jd:
        require_review_state(root)
        base = folder(root, tag)
        inv = frozen(root,tag)
        check_live(root,inv)
        carried = carry_units(root,tag,inv)
        jobs = [(r,k) for k,u in inv["units"].items() if k not in carried for r in u["roles"]]
        counts = Counter(r for r,k in jobs)
        ensure(len(counts) <= agents <= len(jobs), f"use {len(counts)} to {len(jobs)} isolated contexts")
        slots = Counter({role:1 for role in counts})
        for _ in range(agents-len(slots)):
            role = max((r for r in counts if counts[r]>slots[r]), key=lambda r:(counts[r]/slots[r],r))
            slots[role]+=1
        seats = {}
        for role in sorted(counts):
            keys = [f"{role}-{j+1}" for j in range(slots[role])]
            load_bytes = {s:0 for s in keys}
            seats.update({s:dict(role=role, units=[]) for s in keys})
            for u in sorted((k for r,k in jobs if r==role), key=lambda k:(-inv["units"][k]["bytes"],k)):
                slot = min(keys, key=load_bytes.get)
                seats[slot]["units"].append(u)
                load_bytes[slot] += inv["units"][u]["bytes"]
        work = dict(round=tag, freeze=fp(inv), slots=seats)
        if carried:
            work["carry"] = carried
            work["authorization"] = sealed(base,"carry")["digest"]
        token = fp(work)
        ensure(not (base/"packets").exists() and not (base/"plan.json").exists(), "plan already exists")
        with tempfile.TemporaryDirectory(dir=base) as tmp:
            temp = Path(tmp)/"packets"
            def raw(rel):
                return (jd/"objects"/inv["files"][rel]).read_bytes()
            for slot, job in seats.items():
                role = job["role"]
                packet = temp/slot
                items = []
                if role!="rebuild":
                    for path in inv["context"]:
                        packet_file(packet,"inputs/"+path,raw(path))
                for u in job["units"]:
                    unit = inv["units"][u]
                    source = unit["question"] if role=="rebuild" else unit["path"]
                    name = (f"questions/{u}.txt" if role=="rebuild" else "inputs/"+source)
                    packet_file(packet,name,raw(source))
                    # The opaque ticket includes the complete frozen inventory, including blind tasks.
                    items.append(dict(unit=u, file=name, ticket=fp([token,slot,u]),
                                      outcome="PENDING", finding="", evidence=""))
                packet_file(packet,"response.json",dump(dict(plan=token,slot=slot,role=role,
                            reviewer="",exposure="",items=items)))
                instructions = {"builder":"Construct and justify each result from the supplied material.",
                    "critic":"Find a counterexample or the first unsupported implication. Check assumptions and limits.",
                    "rebuild":"Derive from the supplied questions alone. Give the reasoning before comparing results.",
                    "recompute":"Recompute independently. Give inputs, method, units, tolerance and result."}
                outcome = "REBUILT" if role=="rebuild" else "ACCEPTED"
                message = (instructions[role] + "\nUse a separate context. State actual access and reviewer identity. "
                           "Return response.json with one finding per ticket and keep the originals unchanged. "
                           "For each item record "+outcome+" or OBJECT. Include substantive reasoning in finding. "
                           "For recomputations and reconstructions put the calculation or derivation in evidence. "
                           "This packet does not authorize sharing or additional spending.\n")
                packet_file(packet,"TASK.md",message.encode())
            temp.rename(base/"packets")
        seal(base,"plan",work)
        return dict(plan=token, packets=str(base/"packets"), assignments={s:len(x["units"]) for s,x in seats.items()})


def planned(base, inv):
    work = sealed(base,"plan")
    ensure(work["freeze"]==fp(inv) and work["round"]==base.name,"plan from another freeze")
    carried = work.get("carry", [])
    if carried:
        ensure(work.get("authorization")==sealed(base,"carry")["digest"],"changed carry authorization")
        ensure(carry_units(base.parents[2],base.name,inv)==carried,"stale carry decision")
    expected = Counter((u,r) for u,t in inv["units"].items() if u not in carried for r in t["roles"])
    actual = Counter((u,a["role"]) for a in work["slots"].values() for u in a["units"])
    ensure(actual == expected and all(ID.fullmatch(s) for s in work["slots"]), "incomplete plan")
    for s, job in work["slots"].items():
        folder = base/"packets"/s
        expected = {}
        if job["role"] != "rebuild":
            expected.update({"inputs/"+p:inv["files"][p] for p in inv["context"]})
        for u in job["units"]:
            unit = inv["units"][u]
            if job["role"]=="rebuild":
                expected["questions/"+u+".txt"] = inv["files"][unit["question"]]
            else:
                expected["inputs/"+unit["path"]] = unit["sha256"]
        for rel,h in expected.items():
            source = folder/rel
            ensure(source.resolve()==source and HASH(source)==h, "modified review packet: "+rel)
        if job["role"]=="rebuild":
            actual = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
            ensure(actual == set(expected)|{"TASK.md","response.json"}, "unexpected file in blind packet")
    return work


def validate_response(work, reply):
    stamp, s = fp(work), reply["slot"]
    ensure(s in work["slots"] and reply["plan"] == stamp, "wrong plan or reviewer slot")
    job = work["slots"][s]
    role = job["role"]
    ensure(role == reply["role"], "wrong role")
    for field in ("reviewer","exposure"):
        claims.require_text(reply[field],field)
    items = reply["items"]
    ensure(Counter(x["unit"] for x in items) == Counter(job["units"]), "incomplete or duplicate receipts")
    for x in items:
        ensure(x["ticket"] == fp([stamp,s,x["unit"]]), "wrong ticket")
        claims.require_text(x["finding"], "finding")
        expected = "REBUILT" if role=="rebuild" else "ACCEPTED"
        ensure(x["outcome"] in (expected,"OBJECT"), "need " + expected + " or OBJECT")
        if role in ("recompute","rebuild"):
            claims.require_text(x.get("evidence"), "derivation or recomputation")
    return s


def pin(root, base, name, source, raw):
    h = journal.digest(raw)
    ensure(HASH(ref(root,source))==h, "file changed during intake")
    journal.store_object(root/".research-journal/objects"/h,h,raw)
    seal(base, name, dict(path=source, digest=h))


def pinned(root, base, name):
    r = sealed(base,name)
    h = r["digest"]
    ensure(journal.is_valid_hex64(h), "invalid receipt digest")
    raw = (root/".research-journal/objects"/h).read_bytes()
    ensure(journal.digest(raw)==h and HASH(ref(root,r["path"]))==h,
           "receipt changed after submission: " + r["path"])
    return json.loads(raw),h


def responses(root,base,work):
    results = {}
    for s in work["slots"]:
        if (base/("receipt-"+s+".json")).is_file():
            reply,h = pinned(root,base,"receipt-"+s)
            ensure(validate_response(work, reply)==s, "misassigned response")
            results[s] = reply,h
    ensure(len({r["reviewer"].strip().casefold() for r,h in results.values()}) == len(results),
           "a reviewer identity was reused across isolated slots")
    return results


def submit(root,tag,source):
    with journal.locked(root,True):
        require_review_state(root)
        base = folder(root,tag)
        inv = frozen(root,tag)
        check_live(root,inv)
        work = planned(base,inv)
        raw = ref(root,source).read_bytes()
        reply = json.loads(raw)
        s = validate_response(work,reply)
        others = responses(root,base,work)
        ensure(reply["reviewer"].strip().casefold() not in
               {r["reviewer"].strip().casefold() for r,h in others.values()}, "reviewer already assigned")
        pin(root,base,"receipt-"+s,source,raw)
    return dict(submitted=s, digest=journal.digest(raw), units=len(reply["items"]))


def pending(inv, results):
    issues = {}
    for slot,(reply,h) in results.items():
        for item in reply["items"]:
            if item["outcome"] in ("OBJECT","REBUILT"):
                u = item["unit"]
                issues[fp([h,u])] = dict(slot=slot,unit=u,path=inv["units"][u]["path"],
                                          outcome=item["outcome"], finding=item["finding"],
                                          evidence=item.get("evidence",""), reviewer=reply["reviewer"])
    return issues


def decision(issues, answer):
    expected = {x["issue"] for x in answer["decisions"]}
    ensure(issues and expected==set(issues) and len(expected)==len(answer["decisions"]), "address every issue once")
    owner = claims.require_text(answer["adjudicator"],"adjudicator")
    for d in answer["decisions"]:
        ensure(issues[d["issue"]]["reviewer"].strip().casefold()!=owner.strip().casefold(),
               "a reviewer cannot adjudicate their own objection or reconstruction")
        claims.require_text(d["reason"], "comparison and resolution")
        ensure(d["decision"] in ("CONFIRMED","REVISE"), "use CONFIRMED or REVISE")
    return [x["issue"] for x in answer["decisions"] if x["decision"]!="CONFIRMED"]


def reconcile(root,tag,source=None):
    with journal.locked(root, True):
        require_review_state(root)
        base = folder(root,tag)
        inv = frozen(root,tag)
        check_live(root,inv)
        work = planned(base,inv)
        results = responses(root,base,work)
        issues = pending(inv, results)
        if not source:
            return dict(issues=issues, template=dict(adjudicator="",decisions=[
                dict(issue=k,decision="PENDING",reason="") for k in issues]))
        ensure(len(results)==len(work["slots"]), "wait for all slots before closing objections")
        raw = ref(root,source).read_bytes()
        outstanding = decision(issues,json.loads(raw))
        pin(root,base,"adjudication",source,raw)
        return dict(decided=len(issues), revise=outstanding)


def coverage(root,tag, inventory_only=False):
    require_review_state(root)
    if inventory_only:
        return mapping(root,inventory(root))
    base = folder(root,tag)
    inv = frozen(root,tag)
    result = mapping(root,inv)
    result.update(round=tag, verified=False, scope_units=len(inv["units"]))
    try:
        check_live(root,inv)
        result["live"]="CURRENT"
    except (OSError, ValueError) as exc:
        result["live"]=str(exc)
    if not (base/"plan.json").exists():
        result.update(missing_plan=True, reviewed_units=0)
        return result
    work = planned(base,inv)
    reviews = responses(root,base,work)
    issues = pending(inv,reviews)
    unresolved = list(issues)
    if (base/"adjudication.json").is_file():
        answer,_ = pinned(root,base,"adjudication")
        unresolved = decision(issues,answer)
    outstanding = {(issues[k]["slot"],issues[k]["unit"]) for k in unresolved}
    ok = defaultdict(set)
    for u in work.get("carry",[]):
        ok[u].update(inv["units"][u]["roles"])
    result["carried_units"]=len(work.get("carry",[]))
    missing = []
    for s,block in work["slots"].items():
        for u in block["units"]:
            if s in reviews and (s,u) not in outstanding:
                ok[u].add(block["role"])
            else:
                missing.append(dict(path=inv["units"][u]["path"],role=block["role"],slot=s))
    done = sum(ok[k]==set(u["roles"]) for k,u in inv["units"].items())
    result.update(reviewed_units=done, slots_received=len(reviews), slots_planned=len(work["slots"]),
                  missing=missing, issues_to_resolve=unresolved,
                  verified=(not missing and result["live"]=="CURRENT"
                            and not result["outside_review"] and result["graph"] in ("OK","absent")))
    return result


def verify(root,tag,export=None):
    report = coverage(root,tag)
    inv = frozen(root,tag)
    ensure(not report["outside_review"], "declared evidence or presentation outside final review: "
           + ", ".join(report["outside_review"][:12]))
    ensure(report["verified"], "review incomplete, changed or disputed. See audit coverage")
    if (root/claims.GRAPH).exists():
        ensure(report["graph"]=="OK",report["graph"])
        target, files, data = claims.snapshot(root,delivery=True)
        required = set(data.get("presentation",[]))
        for n in data["claims"]:
            for p in n.get("proofs",[n]):
                if n["status"] in claims.DECIDED:
                    required.update(p.get("evidence",[]))
        not_reviewed = required - {x["path"] for x in inv["units"].values()}
        ensure(not not_reviewed, "declared evidence or presentation outside final review: "
               + ", ".join(sorted(not_reviewed)[:12]))
    result = dict(release="VERIFIED", round=tag, units=report["reviewed_units"], exports=len(inv["deliver"]))
    if export:
        ensure(inv["deliver"], "select explicit deliver globs in scope.json")
        dest = root/export
        ensure(dest.resolve().is_relative_to(root) and not dest.exists() and
               dest.suffix.lower()==".zip" and dest.parent.is_dir()
               and not set(dest.resolve().relative_to(root).parts) & RESERVED, "choose a fresh local .zip")
        # Never overwrite a previous handoff or include review packets, receipts or the journal.
        with tempfile.TemporaryDirectory(dir=root/".research-journal") as tmp:
            archive = Path(tmp)/"handoff.zip"
            with zipfile.ZipFile(archive,"x",compression=zipfile.ZIP_DEFLATED) as out:
                for name in inv["deliver"]:
                    b=ref(root,name).read_bytes()
                    ensure(journal.digest(b)==inv["files"][name], "changed during export")
                    out.writestr(zipfile.ZipInfo(name,(2000,1,1,0,0,0)),b,compress_type=zipfile.ZIP_DEFLATED)
            with zipfile.ZipFile(archive) as test:
                ensure(test.testzip() is None and test.namelist()==inv["deliver"],"export verification failed")
            check_live(root, inv)
            with dest.open("xb") as file, archive.open("rb") as src:
                shutil.copyfileobj(src, file)
            ensure(HASH(archive)==HASH(dest), "export mismatch")
            result.update(archive=export, sha256=HASH(dest))
    return result



def lineage(root, inv, units):
    """Conservative file and claim dependencies, including all declared proof routes."""
    if claims.GRAPH not in inv["files"]:
        return {u:None for u in units}
    h = inv["files"][claims.GRAPH]
    graph = load(root/".research-journal/objects"/h)
    definitions = {n["id"]:n for n in graph["claims"]}
    refs, edges = {}, {}
    for k,n in definitions.items():
        routes=n.get("proofs",[n])
        refs[k]={path for p in routes for path in p.get("evidence",[])}
        refs[k].update(n.get("notes",[]))
        edges[k]={d for p in routes for d in p.get("depends_on",[])}
    result={}
    for u in units:
        path=inv["units"][u]["path"]
        group={k for k in definitions if path in refs[k]}
        if path in graph.get("presentation",[]):
            group=set(definitions)
        todo=list(group)
        while todo:
            for dep in edges[todo.pop()]:
                if dep not in group:
                    group.add(dep)
                    todo.append(dep)
        files={p for k in group for p in refs[k]}
        if files - inv["files"].keys():
            result[u]="incomplete"
        else:
            result[u]=fp([{k:definitions[k] for k in group},{f:inv["files"][f] for f in files}])
    return result


def eligible(root, tag, inv, prior):
    ensure(prior!=tag,"a round cannot reuse itself")
    base=folder(root,prior)
    original=frozen(root,prior)
    source=sealed(base,"plan")
    ensure(not source.get("carry"),"use a directly reviewed source round, without a carry chain")
    work=planned(base,original)
    signed=responses(root,base,work)
    ensure(len(signed)==len(work["slots"]),"incomplete source round")
    def context(i):
        return {p:i["files"][p] for p in i["context"]}
    ensure(context(original)==context(inv),"shared context changed")
    direct={u for u,v in inv["units"].items() if original["units"].get(u)==v}
    for reply,_ in signed.values():
        for item in reply["items"]:
            # Require fresh comparison of every reconstruction and every prior objection.
            if item["outcome"]!="ACCEPTED":
                direct.discard(item["unit"])
    old,new=lineage(root,original,direct),lineage(root,inv,direct)
    keep=[u for u in sorted(direct) if old[u]==new[u] and old[u]!="incomplete"]
    return dict(source=prior, target=tag, previous=fp(original), current=fp(inv),
                receipts=fp({s:h for s,(_,h) in signed.items()}),
                include=sorted(inv["units"][u]["path"] for u in keep),
                reviewer="",reason="",unchanged_dependencies=False)


def carry_units(root, tag, inv):
    base=folder(root,tag)
    if not (base/"carry.json").exists():
        return []
    decision,_=pinned(root,base,"carry")
    expected=eligible(root,tag,inv,decision["source"])
    return validate_carry(inv,decision,expected)


def validate_carry(inv,decision,expected):
    for k in ("source","target","previous","current","receipts"):
        ensure(decision[k]==expected[k],"carry decision mismatch: "+k)
    claims.require_text(decision["reviewer"],"reviewer")
    claims.require_text(decision["reason"],"carry reason")
    ensure(decision["unchanged_dependencies"] is True,"confirm shared definitions and undeclared dependencies")
    paths=names(decision["include"],"carry paths")
    ensure(paths and set(paths)<=set(expected["include"]),"ineligible carry or empty selection")
    ensure(len(paths)<len(inv["units"]),"the round needs at least one fresh check")
    return sorted(u for u,d in inv["units"].items() if d["path"] in paths)


def carry(root,tag,prior,source=None):
    with journal.locked(root,True):
        require_review_state(root)
        base=folder(root,tag)
        ensure(not (base/"plan.json").exists(),"choose any carry before planning")
        inv=frozen(root,tag)
        check_live(root,inv)
        expected=eligible(root,tag,inv,prior)
        if not source:
            return expected
        raw=ref(root,source).read_bytes()
        approved=validate_carry(inv,json.loads(raw),expected)
        pin(root, base,"carry",source,raw)
        return dict(carried=len(approved),remaining=len(inv["units"])-len(approved))
