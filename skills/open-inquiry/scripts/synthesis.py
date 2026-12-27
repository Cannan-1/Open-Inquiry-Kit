"""Deterministic retrieval hints from selected notes. Never a proof or a dispatch."""
from collections import defaultdict
from copy import deepcopy
from memory import AXES


def hints(state):
    live = [x for x in state["items"].values() if "stale" not in x and "live_recheck" not in x]
    needs = [n for n in live if n["kind"] == "need"]
    offers = [o for o in live if o["kind"] == "offer"]
    offers.sort(key=lambda x: (not x.get("main"), -x["at"], x["id"]))
    groups = defaultdict(list)
    compare, mismatch = [], []
    unknown = {"?", "unknown", "unspecified", "tbd", "未知", "待定"}
    for n in needs:
        scope = n["scope"]
        missing = [a for a in AXES if scope[a].strip().casefold() in unknown]
        if not missing:
            groups[(n["topic"], *(scope[a] for a in AXES))].append(n)
        for o in offers:
            if o.get("topic") != n["topic"] or [n["id"], o["id"]] in state["ignored"]:
                continue
            diff = [a for a in AXES if a in missing or scope[a] != o["scope"][a]]
            if o["basis"] in ("empirical", "conjecture", "refuted"):
                diff.append("basis")
            pair = dict(need=n["id"], offer=o["id"], basis=o["basis"])
            if diff:
                mismatch.append(dict(pair, check=diff))
            else:
                compare.append(dict(pair, revisit=bool(n.get("paused") and o["at"] > n["at"])))
    shared = []
    for key, rows in groups.items():
        routes = sorted({x["route"] for x in rows})
        if len(routes) > 1:
            shared.append(dict(topic=key[0], routes=routes, needs=[x["id"] for x in rows]))
    shared.sort(key=lambda x: -len(x["routes"]))
    compare.sort(key=lambda x: (not x["revisit"], -state["items"][x["offer"]]["at"]))
    return needs, offers, shared, compare, mismatch


def decisions(state, shared, compare):
    prompts = []
    for k, run in state["progress"].items():
        last = run[-1]
        if last.get("test") in ("crossed", "lost"):
            prompts.append(dict(need=k, trigger=last["test"],
                                question="Recheck the endpoint, constants and downstream implication."))
        elif len(run) == 3 and all(x["impact"] == "technical" and
                                    x.get("test", "unchanged") == "unchanged" for x in run):
            prompts.append(dict(need=k, trigger="three_local",
                                question="If this step were sharp, what would still fail? Test a new representation."))
    if compare:
        prompts.append(dict(trigger="comparison", pair=compare[0],
                            question="Substitute into the original argument. Which hypothesis is still missing?"))
    if shared:
        prompts.append(dict(trigger="shared", needs=shared[0]["needs"],
                            question="Can one estimate settle both uses? Try to separate their assumptions."))
    return prompts


def views(state, seq, nodes, hold, obstacle, mode, changes=()):
    expected = {"derived":"PROVED", "conditional":"CONDITIONAL", "refuted":"REFUTED",
                "empirical":"EMPIRICAL_SUPPORT", "conjecture":"OPEN"}
    state = deepcopy(state)
    for x in state["items"].values():
        if set(x["pins"]).intersection(changes):
            x["live_recheck"] = "source changed"
        if "claim" in x:
            node = nodes.get(x["claim"])
            if (not node or node["status"] != expected[x["basis"]] or node["audit"] == "DISPUTED"):
                x["live_recheck"] = "check graph reference and basis"
    items = state["items"]
    stale = sorted(k for k, x in items.items() if "stale" in x or "live_recheck" in x)
    needs, offers, shared, compare, mismatch = hints(state)
    if hold:
        shared, compare, mismatch = [], [], []
    prompts = decisions(state, shared, compare) if not hold else []
    def describe(x):
        row = {k:v for k,v in x.items() if k != "pins"}
        if x["kind"] == "offer":
            row["review_status"] = "NOTE_ONLY" if x.get("review") else "UNTRACKED"
            if "claim" in x:
                n = nodes.get(x["claim"])
                row["graph_reference"] = (dict(status=n["status"], audit=n["audit"], statement=n["statement"])
                                          if n and not hold else "RECHECK")
        return row
    counts = dict(offers=len(offers), needs=len(needs), stale=len(stale))
    base = dict(hold=hold, counts=counts, recheck=stale)
    if mode == "memory":
        return dict(**base, results=[describe(x) for x in offers], needs=[describe(n) for n in needs],
                    dismissed=state["ignored"], archived_recheck=[describe(items[k]) for k in stale])
    if mode == "connections":
        return dict(**base, compare=compare, mismatch=mismatch,
                    instruction="Check the source arguments before reuse. No inferred implication.")
    if mode == "obstacles":
        return dict(**base, shared=shared,
                    gaps=[dict(id=n["id"], route=n["route"], topic=n["topic"],
                               text=n["text"], paused=n.get("paused", False)) for n in needs])
    if mode == "strategy":
        return dict(**base, gap=obstacle, prompts=prompts,
                    recent={k:[describe_event(x) for x in v] for k,v in state["progress"].items()})
    if hold:
        return base
    return dict(**base, highlights=[dict(id=o["id"], basis=o["basis"], effect=o["effect"],
                                         source=o["sources"][0]) for o in offers[:3]],
                gaps=[dict(id=n["id"], route=n["route"], topic=n["topic"]) for n in needs[:3]],
                shared=shared[:1], compare=compare[:2], mismatches=len(mismatch),
                prompts=[x["trigger"] for x in prompts[:3]],
                updated=(any(x["at"] == seq for x in items.values()) or
                         any(v[-1]["at"] == seq for v in state["progress"].values())))


def describe_event(x):
    return {k:v for k,v in x.items() if k not in ("pins", "kind", "need")}
