"""Opt-in graph schema 3 and user-signed project scale routing."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

ROUTE = "inquiry/route.json"
TIERS = {
    "compact": ("journal", "schema2"),
    "campaign": ("journal", "schema2", "focus", "schema3", "packets"),
}
FORBIDDEN_SIGNERS = {
    "agent", "assistant", "ai", "model", "llm", "bot", "system",
    "auto", "self", "pending", "unknown", "none", "tbd", "unsigned",
    "open-inquiry", "$open-inquiry", "codex", "gpt", "claude", "gemini",
}
ROUTE_RESERVED = {".research-journal", ".git", ".agents", ".claude", "__pycache__"}
LINKS = {"strengthens", "alternative_proof", "removes_assumption",
         "specializes", "supersedes_method", "independent_of"}
ID = re.compile(r"[A-Za-z][A-Za-z0-9_.-]*")
MARK = re.compile(rb"(?m)^<!-- oik:(unit [A-Za-z][A-Za-z0-9_.-]*|end) -->\r?(?:\n|$)")


def ensure(ok, message):
    if not ok:
        raise ValueError(message)


def names(seq, label):
    ensure(isinstance(seq, list) and all(isinstance(x, str) and x.strip() for x in seq)
           and len(seq) == len(set(seq)), "expected distinct strings in " + label)
    return seq


def _sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as fp:
        for chunk in iter(lambda: fp.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _safe_project_file(root, rel, label):
    ensure(isinstance(rel, str) and rel.strip(), "expected nonempty path for " + label)
    p = root / rel
    ensure(not p.is_symlink() and p.is_file(), "missing or unsafe " + label + ": " + rel)
    resolved = p.resolve(strict=True)
    ensure(resolved == p and resolved.is_relative_to(root)
           and resolved.relative_to(root).as_posix() == rel
           and not set(k.lower() for k in resolved.parts[len(root.parts):]) & ROUTE_RESERVED,
           "unsafe project path for " + label + ": " + rel)
    return p


def _card_digest(root):
    card = root / "problem-card.md"
    if not card.exists() and not card.is_symlink():
        return None
    _safe_project_file(root, "problem-card.md", "problem card")
    return _sha256_file(card)


def valid_route_features(tier, features=None):
    ensure(tier in TIERS, "tier must be 'compact' or 'campaign'")
    allowed = TIERS[tier]
    if features is None:
        raw = list(allowed)
    else:
        raw = names(list(features), "features")
    ensure("journal" in raw, "route features must include 'journal'")
    extra = sorted(set(raw) - set(allowed))
    ensure(not extra, f"tier {tier!r} forbids {extra}; use 'campaign' with user sign-off")
    if tier == "campaign":
        ensure(set(raw) & {"focus", "schema3", "packets"},
               "campaign tier must enable at least one of focus, schema3 or packets (otherwise choose compact)")
    ordered = [f for f in TIERS["campaign"] if f in raw]
    disabled = [f for f in TIERS["campaign"] if f not in ordered]
    return ordered, disabled


def check_user_signer(value):
    ensure(isinstance(value, str) and value.strip(), "user signature required in signed_by")
    cleaned = " ".join(value.strip().split())
    token = cleaned.lower().strip("<>[]()\"' ")
    ensure(token not in FORBIDDEN_SIGNERS
           and not token.startswith(("agent:", "assistant:", "auto:", "bot:", "model:")),
           "route must be signed by the user/author, never by an agent or placeholder")
    return cleaned


def propose_route(root, tier, features=None, rationale=None):
    active, disabled = valid_route_features(tier, features)
    if rationale is None:
        rationale = (
            "Compact inquiry: keep governance lightweight and spend budget on derivations, tests and prose."
            if tier == "compact" else
            "Long-horizon campaign: enable user-approved continuity, proof-route or multi-reviewer packet governance."
        )
    else:
        ensure(isinstance(rationale, str) and rationale.strip(), "expected nonempty route rationale")
        rationale = " ".join(rationale.strip().split())
    return dict(
        schema=1,
        tier=tier,
        features=active,
        disabled=disabled,
        problem_card_sha256=_card_digest(root),
        rationale=rationale,
        decision="PENDING",
        signed_by="",
        signed_utc="",
    )


def _validate_route_doc(root, doc, require_receipt=True):
    ensure(isinstance(doc, dict) and doc.get("schema") == 1, "expected route schema 1")
    tier = doc.get("tier")
    active, disabled = valid_route_features(tier, doc.get("features"))
    ensure(doc.get("features") == active and doc.get("disabled") == disabled,
           "route features do not match tier specification")
    ensure(isinstance(doc.get("rationale"), str) and doc["rationale"].strip(), "missing route rationale")
    ensure(doc.get("decision") == "APPROVED",
           "dispatch route is PENDING; obtain user sign-off before proceeding")
    signer = check_user_signer(doc.get("signed_by"))
    live_card = _card_digest(root)
    pinned_card = doc.get("problem_card_sha256")
    if live_card is not None and pinned_card is not None:
        ensure(pinned_card == live_card,
               "problem-card.md changed after route sign-off; re-confirm dispatch route with the user")
    elif live_card is None:
        ensure(pinned_card is None, "problem-card.md referenced by signed route is missing")
    if require_receipt:
        rel = doc.get("approval_file")
        ensure(isinstance(rel, str) and rel != ROUTE, "missing separate route approval receipt")
        ap = _safe_project_file(root, rel, "route approval receipt")
        ensure(_sha256_file(ap) == doc.get("approval_sha256"),
               "route approval receipt changed after sign-off")
    return dict(
        tier=tier,
        features=active,
        disabled=disabled,
        signed_by=signer,
        signed_utc=str(doc.get("signed_utc") or ""),
        approval_file=doc.get("approval_file"),
        problem_card_sha256=live_card if live_card is not None else pinned_card,
    )


def sign_route(root, approval_rel, replace_fn, canonical_fn):
    ensure(approval_rel != ROUTE, "store user approval in a separate file before signing " + ROUTE)
    ap = _safe_project_file(root, approval_rel, "route approval receipt")
    raw = json.loads(ap.read_bytes())
    checked = _validate_route_doc(root, raw, require_receipt=False)
    utc = raw.get("signed_utc")
    utc = utc.strip() if isinstance(utc, str) and utc.strip() else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    record = dict(
        schema=1,
        tier=checked["tier"],
        features=checked["features"],
        disabled=checked["disabled"],
        problem_card_sha256=_card_digest(root),
        rationale=" ".join(raw["rationale"].strip().split()),
        decision="APPROVED",
        signed_by=checked["signed_by"],
        signed_utc=utc,
        approval_file=approval_rel,
        approval_sha256=_sha256_file(ap),
    )
    (root / "inquiry").mkdir(exist_ok=True)
    dest = root / ROUTE
    ensure(not dest.is_symlink(), "unsafe " + ROUTE)
    replace_fn(dest, canonical_fn(record))
    return dict(routed=True, status="SIGNED", path=ROUTE,
                **{k: record[k] for k in ("tier", "features", "disabled", "signed_by", "signed_utc", "approval_file")})


def check_route(root, need=None):
    path = root / ROUTE
    if not path.exists() and not path.is_symlink():
        return None
    _safe_project_file(root, ROUTE, "dispatch route")
    info = _validate_route_doc(root, json.loads(path.read_bytes()), require_receipt=True)
    if need is not None:
        ensure(need in info["features"],
               f"signed {info['tier']!r} route disables {need!r} (signed by {info['signed_by']}); "
               "obtain user sign-off via 'inquiry.py route' before enabling it")
    return info


def route_status(root):
    info = check_route(root)
    if info is None:
        return dict(
            routed=False,
            status="UNROUTED",
            action="Pause before substantial work: ask the user to choose 'compact' or 'campaign' and sign via 'inquiry.py route'.",
        )
    return dict(routed=True, status="SIGNED", path=ROUTE, **info)


def split_units(raw):
    """All unmarked bytes and the unit directory are common context."""
    common, parts, active, offset = [], {}, None, 0
    for m in MARK.finditer(raw):
        block = raw[offset:m.start()]
        ensure(b"<!-- oik:" not in block, "malformed unit tag")
        word = m[1].decode()
        if word == "end":
            ensure(active and block.strip(), "missing or empty unit")
            parts[active] = block
            active = None
        else:
            active_id = word.split()[1]
            ensure(active is None and active_id not in parts, "nested or duplicate unit")
            common.append(block)
            active = active_id
        common.append(m[0])
        offset = m.end()
    ensure(active is None and b"<!-- oik:" not in raw[offset:] and parts, "bad or missing unit tags")
    return b"".join(common) + raw[offset:], parts


def check_links(data, nodes, deps):
    for edge in data.get("relations", []):
        op, a, b = edge["kind"], edge["from"], edge["to"]
        ensure(op in LINKS and a in nodes and b in nodes and a != b, "invalid relation")
        ensure(str(edge.get("reason") or "").strip(), "state why the relation holds")
        if op == "removes_assumption":
            prem = edge.get("premise")
            def premises(n):
                return set(n["assumptions"]) | ({n["extra"]} if "extra" in n else set())
            ensure(prem in premises(nodes[b]) - premises(nodes[a]), "missing removed premise")
        if op == "independent_of":
            seen, todo = set(), [a]
            while todo:
                cur = todo.pop()
                if cur not in seen:
                    seen.add(cur)
                    todo.extend(deps[cur])
            ensure(b not in seen, "independent_of conflicts with a declared path")
        if op == "alternative_proof":
            ensure(all(nodes[a].get(k) == nodes[b].get(k)
                       for k in ("statement", "assumptions", "status", "extra", "exports")),
                   "alternative_proof requires equal scope")


def evidence(api, root, proof, files, cache):
    refs = names(proof["evidence"], "proof evidence")
    select = proof.get("parts", {})
    ensure(refs and isinstance(select, dict) and set(select) <= set(refs), "missing proof evidence")
    result = {}
    for rel in refs:
        doc = api.bind_file(root, rel, "proof", files)
        if rel not in select:
            result[rel] = files[rel]
            continue
        only = names(select[rel], "parts")
        if rel not in cache:
            cache[rel] = split_units(doc.read_bytes())
        common, chunks = cache[rel]
        ensure(only and set(only) <= chunks.keys(), f"unknown part of {rel}")
        result[rel] = {"shared": api.hashlib.sha256(common).hexdigest(),
                       "units": {k: api.hashlib.sha256(chunks[k]).hexdigest() for k in only}}
    return result


def analyze(api, root, data, files):
    check_route(root, "schema3")
    nodes, deps, contracts, rows, cache = {}, {}, {}, {}, {}
    for n in data["claims"]:
        k = n["id"]
        ensure(ID.fullmatch(k) and k not in nodes, "duplicate or invalid claim id")
        nodes[k] = n
        api.require_text(n["statement"], "statement")
        names(n["assumptions"], "assumptions")
        status = n["status"]
        api.check_status(status, n["audit"])
        allowed = {"id", "statement", "assumptions", "status", "audit", "proofs", "exports", "revision"}
        if status == "CONDITIONAL":
            api.require_text(n["extra"], "extra")
            allowed.add("extra")
        if status in ("OPEN", "SUPERSEDED"):
            field = "gap" if status == "OPEN" else "replacement"
            api.require_text(n[field], field)
            allowed.update([field, "notes"])
            for rel in names(n.get("notes", []), "notes"):
                api.bind_file(root, rel, "notes", files)
            ensure(n["audit"] != "INDEPENDENT", "review unresolved issues separately")
        ensure(set(n) <= allowed, f"unexpected fields on {k}: {sorted(set(n)-allowed)}")
        names(n.get("exports", []), "exports")
        ensure(type(n.get("revision", 0)) is int and n.get("revision", 0) >= 0, "invalid revision")
        contracts[k] = api.fingerprint({f: v for f, v in n.items() if f not in ("proofs","audit","notes")})
        proofs = n.get("proofs", [])
        ensure(isinstance(proofs, list) and bool(proofs) == (status in api.DECIDED),
               f"give {k} proof paths only for a settled result")
        deps[k] = []
        rows[k] = {}
        for p in proofs:
            label = p["id"]
            ensure(ID.fullmatch(label) and label not in rows[k], f"bad proof id on {k}")
            ensure(set(p) <= {"id","depends_on","uses","evidence","parts","seal","consumes"}, "unknown proof fields")
            for dep in names(p["depends_on"], "depends_on"):
                if dep not in deps[k]:
                    deps[k].append(dep)
            rows[k][label] = {"source": p}
    target = api.target_key(data)
    for k in (target, data.get("active_target",target)):
        ensure(k in nodes and nodes[k]["status"] != "SUPERSEDED", "bad target or active_target")
    for k in nodes:
        todo = set()
        while nodes[k]["status"] == "SUPERSEDED":
            ensure(k not in todo, "circular replacement")
            todo.add(k)
            k = nodes[k]["replacement"]
    outputs = names(data.get("presentation", []), "presentation")
    for p in outputs:
        api.bind_file(root, p, "presentation", files)
    reserved = set(outputs)
    for group in rows.values():
        for row in group.values():
            p = row["source"]
            if "seal" in p:
                reserved.add(p["seal"]["receipt"])
    receipts = [r["source"]["seal"]["receipt"] for group in rows.values()
                for r in group.values() if "seal" in r["source"]]
    ensure(len(receipts)==len(set(receipts)) and not set(outputs).intersection(receipts),
           "use distinct receipts outside presentation")
    for node in nodes.values():
        ensure(not reserved.intersection(node.get("notes",[])), "keep notes outside presentation and receipts")
    order, visiting, blocked = {}, set(), set()
    # The short import still binds the immediate supplier's own proof bytes.
    boundaries = {}

    def visit(k):
        if k in order:
            return
        ensure(k not in visiting and k in nodes, f"missing or cyclic dependency {k}")
        visiting.add(k)
        n = nodes[k]
        for j in deps[k]:
            visit(j)
        for label, row in rows[k].items():
            p = row["source"]
            parents = p["depends_on"]
            row.update(valid=False, contract=contracts[k])
            try:
                read = p.get("consumes", {})
                ensure(isinstance(read, dict) and set(read) <= set(parents), "bad consumes on " + k)
                check = [k + ":" + item for item in n.get("exports", [])]
                for j, items in read.items():
                    ensure(names(items, "consumes") and set(items) <= set(nodes[j].get("exports", [])),
                           f"{k} must name existing nonempty exports of {j}")
                    check.extend(j + ":" + item for item in items)
                row["checks"] = sorted(check)
                cut = [j for j in parents if j in read and j in boundaries]
                row["local_boundary"] = cut
                imports = api.fingerprint({j: (["checked", boundaries[j]] if j in cut
                                               else ["full", order[j]]) for j in parents})
                row["imports"] = imports
                ensure(not reserved.intersection(p["evidence"]), "receipt or presentation used as proof")
                inputs = evidence(api, root, p, files, cache)
                binding = dict(claim=k, proof=label, contract=contracts[k], imports=imports,
                               audit=n["audit"], inputs=inputs, uses=p.get("uses", {}))
                if read:
                    binding["consumes"] = read
                row["basis"] = api.fingerprint(binding)
                # A single, fully named intermediate proof may absorb an import-only
                # revision after re-review. Its own text, uses and parent contracts stay pinned.
                if (len(rows[k]) == 1 and n.get("exports") and parents
                        and set(read) == set(parents)):
                    boundaries[k] = api.fingerprint(dict(binding, imports={j: contracts[j] for j in parents}))
                allowed = {"PROVED", "REFUTED", "CONDITIONAL"}
                if n["status"] == "EMPIRICAL_SUPPORT":
                    allowed.add("EMPIRICAL_SUPPORT")
                for j in parents:
                    ensure(nodes[j]["status"] in allowed and j not in blocked, f"unavailable input {j}")
                api.validate_inference(dict(n, depends_on=parents, uses=p.get("uses", {})), nodes)
                row["ready"] = True
                seal = p.get("seal")
                ensure(seal, "unsigned proof")
                ref = seal["receipt"]
                doc = api.bind_file(root, ref, "receipt", files)
                ensure(files[ref] == seal["digest"], "changed receipt")
                receipt = json.loads(doc.read_bytes())
                for name in ("basis", "contract", "imports"):
                    ensure(row[name] == seal[name] == receipt[name], f"changed {name}")
                validate(api, receipt, k, label, n["audit"])
                validate_checks(api, root, row, receipt, files)
                row.update(valid=True)
            except (ValueError, OSError, KeyError, TypeError) as exc:
                row["reason"] = str(exc)
                # Retain every existing receipt as archive evidence even for a blocked path.
                if "seal" in p:
                    ref = p["seal"]["receipt"]
                    if (root/ref).is_file():
                        api.bind_file(root, ref, "receipt", files)
        if rows[k] and not any(r["valid"] for r in rows[k].values()):
            blocked.add(k)
        order[k] = api.fingerprint([contracts[k], [(r.get("basis"), r["valid"]) for r in rows[k].values()]])
        visiting.remove(k)

    for k in nodes:
        visit(k)
    check_links(data, nodes, deps)
    return (data, nodes, order, blocked, files), rows, deps


def validate(api, receipt, key, label, audit):
    ensure(receipt["claim"] == key and receipt["proof"] == label and receipt["audit"] == audit,
           "receipt does not match proof and audit")
    for f in ("reviewer","exposure","finding"):
        api.require_text(receipt[f], f)
    ensure(receipt["outcome"] == "ACCEPTED", "unaccepted receipt")
    change = receipt["change"]
    ensure(change in ("initial","editorial","local","interface","imports","renew"), "bad change class")
    if change in ("editorial","local","imports","renew"):
        ensure(receipt.get("same_contract") is True, "confirm unchanged promises explicitly")


def validate_checks(api, root, row, receipt, files):
    """Bind each named promise to the reviewed proof, including part selection."""
    items = receipt.get("checks", {})
    ensure(isinstance(items, dict) and set(items) == set(row["checks"]),
           "record exactly the named imports and exports")
    proof = row["source"]
    cache = {}
    for name, entry in items.items():
        ensure(isinstance(entry, dict), "expected an evidence check for " + name)
        rel = entry.get("file")
        ensure(rel in proof["evidence"], "cite the current proof evidence for " + name)
        api.require_text(entry.get("why"), name + " reasoning")
        quote = api.require_text(entry.get("quote"), name + " exact quote").encode()
        if rel not in cache:
            raw = api.bind_file(root, rel, "proof", files).read_bytes()
            ensure(api.hashlib.sha256(raw).hexdigest() == files[rel], "proof changed during review")
            selected = proof.get("parts", {}).get(rel)
            if selected:
                _, pieces = split_units(raw)
                cache[rel] = [pieces[unit] for unit in selected]
            else:
                cache[rel] = [raw]
        ensure(any(quote in block for block in cache[rel]), "quote outside the reviewed proof: " + name)


def proposal(key, label, row, audit, change=None):
    old = row["source"].get("seal", {})
    ensure(row.get("ready"), row.get("reason", "unavailable proof"))
    if not old:
        level = "initial"
    elif old["contract"] != row["contract"]:
        level = "interface"
    elif old["imports"] != row["imports"]:
        level = "imports"
    elif old["basis"] == row["basis"]:
        level = "renew"
    else:
        level = "local"
    if change:
        ensure(level == change or (level == "local" and change == "editorial"),
               f"change requires {level} review")
        level = change
    proposal_data = dict(claim=key, proof=label, audit=audit, change=level,
                previous=old.get("basis"), previous_receipt=old.get("digest"),
                basis=row["basis"], contract=row["contract"], imports=row["imports"],
                same_contract=None, reviewer="", exposure="", finding="", outcome="PENDING")
    if row["checks"]:
        proposal_data["checks"] = {key: dict(file="", quote="", why="") for key in row["checks"]}
    return proposal_data


def sign(api, root, analysis, key, label, path):
    (data, nodes, _, _, files), rows, _ = analysis
    row = rows[key][label]
    ensure(path not in files, "use a fresh receipt file")
    doc = api.bind_file(root, path, "receipt", files)
    receipt = json.loads(doc.read_bytes())
    expected = proposal(key, label, row, nodes[key]["audit"], receipt["change"])
    for field in expected.keys() - {"reviewer","exposure","finding","outcome","same_contract","checks"}:
        ensure(receipt[field] == expected[field], "receipt mismatch: " + field)
    validate(api, receipt, key, label, nodes[key]["audit"])
    validate_checks(api, root, row, receipt, files)
    row["source"]["seal"] = dict(receipt=path, digest=files[path],
                                 **{name: row[name] for name in ("contract","imports","basis")})
    api.commit_graph(root, data, files)
    print("Recorded", receipt["change"], key, label)


def convert(data):
    """Write a preview to stdout. No receipt can be carried across a schema change."""
    out = {"schema": 3, "target": data["target"], "claims": []}
    for k in ("active_target","presentation","relations"):
        if k in data:
            out[k] = data[k]
    for n in data["claims"]:
        c = {k:n[k] for k in ("id","statement","assumptions","status","audit","extra","gap","replacement") if k in n}
        if n["status"] in ("OPEN","SUPERSEDED"):
            c["notes"] = n["evidence"]
            if n["audit"] == "INDEPENDENT":
                c["audit"] = "PENDING"
        else:
            c["proofs"] = [dict(id="primary", **{k:n[k] for k in ("depends_on","evidence","uses") if k in n})]
        out["claims"].append(c)
    return out
