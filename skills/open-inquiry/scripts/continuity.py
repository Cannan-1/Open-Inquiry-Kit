"""A read-only digest of the latest verified checkpoint. No automatic spend or target edits."""
from collections import Counter
from contextlib import redirect_stdout
from datetime import datetime
import io
import json
import math
from pathlib import Path
import re

import journal
import claims
import review
import routes
from routes import ensure, names


def clip(s,n=240):
    t = " ".join(str(s).split())
    return t if len(t)<=n else t[:n-1]+"…"


def short(s,n=240):
    return clip(s,n) if s else None


def budget(focus):
    b = focus.get("budget")
    if b is None:
        return None
    ensure(isinstance(b,dict) and b.get("unit"), "budget needs unit, cap, spent and reserve")
    for k in ("cap","spent","reserve"):
        v = b[k]
        ensure(type(v) in (int,float) and math.isfinite(v) and v>=0,"use a finite nonnegative budget")
    return dict(unit=b["unit"], remaining=max(0,b["cap"]-b["spent"]),
                research=max(0,b["cap"]-b["spent"]-b["reserve"]))


def schedule(focus, stopped=False):
    """Prioritize explicit obligations, then estimated information per cost. Never infer probabilities."""
    b = budget(focus)
    choices = []
    for i,r in enumerate(focus.get("routes",[])):
        for k in ("action","if_yes","if_no"):
            claims.require_text(r[k],k)
        priority = r.get("priority","normal")
        ensure(priority in ("obligation","challenge","normal","explore"),"invalid route priority")
        v = r.get("cost")
        if v is not None:
            ensure(type(v) in (int,float) and math.isfinite(v) and v>0,"cost must be positive")
        allowed = not stopped and (not b or (v is not None and v<=b["research"]))
        score = None
        if all(r.get(k) is not None for k in ("chance","yes_value","no_value","cost")):
            p,x,y = r["chance"],r["yes_value"],r["no_value"]
            ensure(all(type(f) in (int,float) and math.isfinite(f) for f in (p,x,y)) and
                   0<=p<=1 and min(x,y)>=0,"invalid route estimates")
            score = (p*x+(1-p)*y)/v
        label = "HOLD" if not allowed else ("ESTIMATE" if b is None else "FITS")
        result = dict(action=clip(r["action"],115),priority=priority,cost=v,fit=label,
                      if_yes=clip(r["if_yes"],75),if_no=clip(r["if_no"],75))
        if score is not None:
            result["estimated_value_per_cost"]=round(score,5)
        choices.append((not allowed,priority!="obligation",i,score,result))
    # Incomparable or missing estimates preserve the researcher's order within each group.
    comparable = all(t[3] is not None for t in choices)
    choices.sort(key=lambda t:(t[0],t[1],-t[3] if comparable else t[2]))
    return [t[-1] for t in choices][:3]


def recent(jd,r):
    count, moved, first = 1, False, r
    active=r.get("active_target")
    if active is None:
        return 0, False
    for i in range(r["sequence"]-1,max(0,r["sequence"]-64),-1):
        path = jd/f"records/{i:09d}.json"
        if not path.is_file():
            break
        try:
            env=json.loads(path.read_bytes())
            prev=env["record"]
            if (env["sha256"]!=first.get("parent_sha256")
                or journal.digest(journal.canonical(prev))!=env["sha256"]
                or prev.get("active_target")!=active):
                break
            count+=1
            moved |= prev.get("obstacle")!=r.get("obstacle") or prev.get("next")!=r.get("next")
            first=prev
        except (ValueError,KeyError,TypeError):
            break
    return count,moved


def brief(root,tag,compact=False,view=None):
    jd=root/".research-journal"
    r=review.guard(root)
    route_info, route_err = None, None
    if (root/routes.ROUTE).exists() or (root/routes.ROUTE).is_symlink():
        try:
            route_info = routes.check_route(root)
        except (ValueError,OSError,KeyError,TypeError) as err:
            route_err = clip(err,180)
    if not r:
        out = dict(project="UNINITIALIZED", permission="Check the current request and budget.")
        if route_info:
            out["route"] = dict(tier=route_info["tier"], features=route_info["features"], signed_by=route_info["signed_by"])
        elif route_err:
            out["route_error"] = route_err
        if view:
            out.update(hold=True, instruction="No verified checkpoint.")
        return out
    files={i["path"]:i["sha256"] for i in r["evidence"]}
    changes=[]
    for p,h in files.items():
        f=root/p
        if not f.is_file() or not f.resolve().is_relative_to(root) or claims.file_digest(f)!=h:
            changes.append(p)
    for p in (claims.GRAPH, "UPDATE.md","problem-card.md","inquiry/focus.json","inquiry/scope.json", routes.ROUTE):
        if (root/p).is_file() and p not in files:
            changes.append(p)
    warnings=[]
    disabled_inputs = False
    if route_err:
        warnings.append("Dispatch route hold: " + route_err)
        if routes.ROUTE not in changes:
            changes.append(routes.ROUTE)
    elif route_info:
        if "focus" not in route_info["features"] and (root/"inquiry/focus.json").exists():
            disabled_inputs = True
            warnings.append("Signed route disables focus.json; remove it or obtain user sign-off to upgrade route.")
        if "packets" not in route_info["features"] and (root/"inquiry/scope.json").exists():
            disabled_inputs = True
            warnings.append("Signed route disables scope.json packet review; remove it or obtain user sign-off to upgrade route.")
    if changes:
        warnings.append("Inspect live changes before resuming. Recorded instructions may be stale.")
    focus={}
    if (not route_err and (not route_info or "focus" in route_info["features"])
            and "inquiry/focus.json" in files and "inquiry/focus.json" not in changes):
        focus=review.load(root/"inquiry/focus.json")
    active=r.get("active_target")
    count,moved=recent(jd,r)
    if focus.get("working") and focus["working"]!=active:
        warnings.append("Working note and active target disagree. Reconcile without changing the goal.")
    if count>=3 and moved:
        warnings.append(f"Focus {active!r} unchanged across {count} saves while the work moved. Check its relevance.")
    nodes={}
    current = None
    if claims.GRAPH in files and claims.GRAPH not in changes:
        try:
            with redirect_stdout(io.StringIO()):
                tgt, inputs, data = claims.snapshot(root, delivery=r.get("delivery")=="DELIVERED")
            ensure(tgt["status"]==r["status"] and all(files.get(k)==v for k,v in inputs.items()),
                   "graph inputs differ from checkpoint")
            nodes={n["id"]:n for n in data["claims"]}
            current=nodes.get(active)
            if current and current["status"] in claims.DECIDED and r["status"]=="OPEN":
                warnings.append("Recorded working lemma already has a result. Check the next gap.")
        except (ValueError,TypeError,KeyError,OSError) as err:
            warnings.append("Graph reconciliation required: "+clip(err,120))
            changes.append("claim basis")
    statuses=Counter(n["status"] for n in nodes.values())
    settled=[n for n in nodes.values() if n["status"] in claims.DECIDED]
    highlights=names(focus.get("results",[]),"results")
    if highlights:
        ranked=[nodes[k] for k in highlights if k in nodes and nodes[k]["status"] in claims.DECIDED]
        if len(ranked)!=len(highlights):
            warnings.append("Some focus results are unavailable. Reconcile the graph and focus note.")
            changes.append("focus results")
    else:
        ranked=list(reversed(settled))
    issues=focus.get("open_questions")
    if issues is not None:
        names(issues,"open_questions")
    final_review="NOT_TRACKED"
    handoff=r.get("delivery","UNKNOWN")
    verified=False
    if (review.folder(root,tag)/"freeze.json").exists():
        try:
            state=review.coverage(root,tag)
            final_review="COMPLETED" if state["verified"] else "INCOMPLETE"
            if state["verified"]:
                review.verify(root,tag)
                verified=True
        except (OSError,ValueError,TypeError,KeyError) as err:
            final_review="RECHECK"
            warnings.append(clip(err))
    done = handoff=="DELIVERED"
    project = ("RECONCILE" if changes else
               "COMPLETED" if done and verified else "HANDED_OFF" if done else "IN_PROGRESS")
    ans=dict(checkpoint=r["sequence"], utc=r["utc"], project=project,
             research=r["status"], target_audit=r.get("audit","UNKNOWN"),
             final_review=final_review, delivery="VERIFIED" if done and verified and not changes else handoff,
             open_claims=statuses["OPEN"] if nodes else None,
             open_problems=len(issues) if issues is not None else None,
             active_target=active, consecutive_saves=count, counts=dict(statuses), warnings=warnings)
    if route_info:
        ans["route"]=dict(tier=route_info["tier"], features=route_info["features"], signed_by=route_info["signed_by"])
    elif route_err:
        ans["route_error"]=route_err
    if compact:
        return ans
    available = budget(focus)
    stopped=bool(changes or done or disabled_inputs or focus.get("frozen") or (available and available["research"] <= 0)
                 or r.get("audit") == "DISPUTED" or final_review in ("RECHECK", "INCOMPLETE"))
    if r.get("memory_reset"):
        warnings.append("Reselect scoped results after amendment or recovery.")
    if "memory_sha256" in r or view:
        import synthesis
        state=journal.read_memory(jd,r) or dict(items={},ignored=[],progress={})
        summary=synthesis.views(state,r["sequence"],nodes,stopped,r["obstacle"],view,changes)
        if view:
            return dict(view=view, checkpoint=r["sequence"], project=project, research=r["status"],
                        warnings=warnings, changed=changes[:6], **summary)
        ans["memory"]=summary
    if not current and active:
        warnings.append("Current graph unavailable. Recheck against archived evidence.")
    return dict(**ans,original=clip(r["problem"],300),working=short(current["statement"] if current else r["obstacle"],160),
                next_gap=clip(r["obstacle"],280), paper=short(focus.get("paper"),220),
                selection=short(focus.get("selection"),170),
                result_order="curated" if highlights else "last listed, not ranked",
                results=[dict(id=n["id"],status=n["status"],statement=clip(n["statement"],140),
                              **({"extra":clip(n["extra"],110)} if "extra" in n else {})) for n in ranked[:3]],
                failed=clip(r["failed"],180), recorded_jobs=clip(r["jobs"],170),
                objections=[clip(x,100) for x in focus.get("objections",[])[:3]],
                open_questions=[clip(x,95) for x in (issues or [])[:5]],
                budget_record=clip(r["budget"],310),available=available, freeze=short(focus.get("freeze"),100),
                last_authority=clip(r["authorization"],220), amendments=short(focus.get("amendments"),160),
                target_amendment=r.get("target_amendment"), changed_count=len(changes),changed=changes[:6],
                recorded_next=clip(r["next"],200),routes=schedule(focus,stopped),
                instruction=("HOLD. Check changes, review, reserve, freeze or handoff." if stopped else
                             "Reconcile live jobs, new instructions, time and spend before acting."))



def impact(root, paths):
    """Potential downstream impact without treating every path as invalid."""
    data = review.load(review.ref(root,claims.GRAPH))
    nodes = {n["id"]:n for n in data["claims"]}
    by_file, edges = {}, {}
    for k,n in nodes.items():
        proofs=n.get("proofs",[n])
        edges[k]={x for p in proofs for x in p.get("depends_on", [])}
        for p in proofs:
            for name in p.get("evidence",[]) + p.get("notes",[]):
                by_file.setdefault(name,set()).add(k)
    response={}
    for path in paths:
        direct=by_file.get(path,set())
        reached=set(direct)
        while True:
            more={k for k,deps in edges.items() if deps & reached}-reached
            if not more:
                break
            reached.update(more)
        signed=sorted(k for k in reached if nodes[k]["audit"]=="INDEPENDENT")
        response[path] = dict(direct=len(direct), downstream_including_direct=len(reached),
             independent_in_scope=len(signed), claims=sorted(reached))
    return dict(meaning="Potential dependency cone only. Use paths or check to determine actual validity.",
                files=response)


def strengthen(root, tag, slot, request):
    """Read-only. A packet freeze fixes inputs. A research freeze forbids exploration."""
    route = routes.check_route(root, "packets")
    ensure(route and route["tier"] == "campaign", "need signed campaign with packets")
    report = brief(root, tag)
    ensure(report["project"] == "IN_PROGRESS" and report["final_review"] == "COMPLETED"
           and not report["instruction"].startswith("HOLD"), "need current, working, fully reviewed checkpoint")
    review.verify(root, tag)
    base = review.folder(root, tag)
    inv = review.frozen(root, tag)
    work = review.planned(base, inv)
    replies = review.responses(root, base, work)
    ensure(slot in replies, "unknown or carried slot")
    reply, receipt = replies[slot]
    ensure(reply["role"] == "critic" and all(x["outcome"] == "ACCEPTED" for x in reply["items"]),
           "use an accepted critic slot without objections")
    raw = review.ref(root, request).read_bytes()
    order = json.loads(raw)
    ensure(set(order) == {"mode","receipt","source","goal","next_reviewer","authorization",
                          "unit","remaining","reserve","limit"}, "check the extension request fields")
    ensure(order["mode"] == "review_then_strengthen" and order["receipt"] == receipt,
           "bind the request to this exact accepted receipt")
    ensure(order["source"] in {inv["units"][x["unit"]]["path"] for x in reply["items"]},
           "select a source this critic checked")
    ensure(order["goal"] in ("drop_assumption","improve_bound","shorter_proof","generalize"),
           "select one extension goal")
    for k in ("authorization","next_reviewer","unit"):
        claims.require_text(order[k],k)
    def distinct(name):
        return " ".join(name.split()).casefold()
    ensure(distinct(order["next_reviewer"]) != distinct(reply["reviewer"]),
           "the extension author cannot review their own extension")
    for k in ("remaining","reserve","limit"):
        v = order[k]
        ensure(type(v) in (int,float) and math.isfinite(v) and v >= 0, "use finite budget amounts")
    limit = order["limit"]
    ensure(0 < limit <= order["remaining"] - order["reserve"], "protect the reserve")
    b = report["available"]
    if b is not None:
        ensure(order["unit"] == b["unit"] and limit <= b["research"], "outside recorded focus budget")
    return dict(state="PROPOSAL_ONLY", round=tag, checkpoint=report["checkpoint"], slot=slot,
                author=reply["reviewer"], request_sha256=journal.digest(raw), **order,
                instruction="Confirm live authority, deadline and uncommitted funds. Save new work separately. "
                            "Require independent review in a fresh round. No change to the receipt or claim.")
