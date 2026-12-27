"""A bounded, evidence-bound reading list. Only the journal writes its snapshots."""
from copy import deepcopy
from fractions import Fraction
import operator
import re

AXES = ("object", "measure", "quantifier", "witness", "assumptions", "limits", "scale")
IMPACTS = ("technical", "conditional", "exclusion", "structural", "direct")
OPS = {"<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge}
LIMIT = {"offer": 15, "need": 15}


def check(ok, message):
    if not ok:
        raise ValueError("memory: " + message)


def text(value, label, size=480):
    check(isinstance(value, str) and value.strip() and len(value) <= size,
          f"{label} requires 1..{size} characters")
    return value


def label(value):
    check(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", text(value, "id", 48)), "invalid id")
    return value


def fields(data, required, optional=()):
    check(isinstance(data, dict) and set(required) <= data.keys() <= set(required) | set(optional),
          f"expected {', '.join(required)} with optional {', '.join(optional)}")


def threshold(t):
    """Compare a declared quantity to a fixed bound using exact rational arithmetic."""
    fields(t, ("old", "new", "op", "bound"))
    check(t["op"] in OPS, "use <, <=, > or >=")
    def rational(s):
        check(re.fullmatch(r"-?\d+(?:/[1-9]\d*|\.\d+)?", text(s, "rational string", 48)),
              "use integers, decimals or fractions as strings")
        return Fraction(s)
    op, b = OPS[t["op"]], rational(t["bound"])
    before, after = (op(rational(t[k]), b) for k in ("old", "new"))
    return "crossed" if after and not before else "lost" if before and not after else "unchanged"


def pins(event, evidence):
    paths = event["sources"]
    check(isinstance(paths, list) and 1 <= len(paths) <= 8, "give 1..8 evidence paths")
    paths = [text(p, "source", 512) for p in paths]
    if "review" in event:
        paths.append(text(event["review"], "review path", 512))
    check(len(set(paths)) == len(paths), "duplicate path or review reused as proof")
    check(all(p in evidence for p in paths), "each source and review must be checkpoint evidence")
    return {p: evidence[p] for p in paths}


def entry(e, evidence, seq):
    kind = e.get("kind")
    check(kind in LIMIT, "expected need or offer")
    common = ("kind", "id", "route", "text", "sources")
    if kind == "offer":
        fields(e, common + ("basis", "effect"), ("premises", "scope", "topic", "review", "replaces", "main", "claim"))
        check(e["basis"] in ("derived", "conditional", "empirical", "conjecture", "refuted"),
              "unknown basis")
        text(e["effect"], "contribution", 220)
        check(type(e.get("main", False)) is bool, "main is a boolean")
        if "claim" in e:
            text(e["claim"], "graph reference", 100)
        if "replaces" in e:
            label(e["replaces"])
    else:
        fields(e, common + ("topic", "scope"), ("paused",))
        check(type(e.get("paused", False)) is bool, "paused is a boolean")
    label(e["id"])
    label(e["route"])
    text(e["text"], "statement")
    if "topic" in e or "scope" in e:
        label(e.get("topic"))
        fields(e.get("scope"), AXES)
        check("premises" not in e, "use scope.assumptions for a keyed result")
        for name in AXES:
            text(e["scope"][name], name, 160)
    else:
        text(e.get("premises"), "premises", 240)
    return dict(e, at=seq, pins=pins(e, evidence))


def fold(prior, delta, evidence, seq):
    """Never auto-retire, auto-refresh or grant authority. One change per gap per save."""
    check(isinstance(delta, list) and len(delta) <= 64, "memory_delta must be a list of at most 64 events")
    state = deepcopy(prior) if prior else dict(version=1, items={}, ignored=[], progress={})
    check(state["version"] == 1, "unsupported version")
    items, progress = state["items"], state["progress"]
    seen, updates, changes = set(items), set(), []
    def changed(x):
        return any(evidence.get(p) != h for p, h in x["pins"].items())
    for item in items.values():
        if changed(item):
            item.setdefault("stale", seq)
    for k, run in list(progress.items()):
        if "stale" in items[k] or any(changed(x) for x in run):
            del progress[k]

    def live(key, kind):
        check(key in items and items[key]["kind"] == kind and "stale" not in items[key],
              f"need a current {kind}: {key}")
        return items[key]

    def retire(key, reason, replacement=None):
        check(key in items, "unknown retirement")
        changes.append(dict(retire=key, reason=text(reason, "reason", 220), replacement=replacement))
        del items[key]
        progress.pop(key, None)

    for event in delta:
        check(isinstance(event, dict), "expected an event object")
        if "retire" in event:
            fields(event, ("retire", "reason"))
            retire(event["retire"], event["reason"])
        elif "dismiss" in event:
            fields(event, ("dismiss", "reason"))
            pair = event["dismiss"]
            check(isinstance(pair, list) and len(pair) == 2, "dismiss [need, offer]")
            n, o = live(pair[0], "need"), live(pair[1], "offer")
            check(n["topic"] == o.get("topic") and pair not in state["ignored"], "no such open pair")
            text(event["reason"], "reason", 220)
            state["ignored"].append(pair)
            changes.append(event)
        elif event.get("kind") == "progress":
            fields(event, ("kind", "need", "impact", "text", "sources"), ("threshold",))
            k = event["need"]
            live(k, "need")
            check(k not in updates and event["impact"] in IMPACTS, "one valid impact per need per save")
            updates.add(k)
            text(event["text"], "what changed", 240)
            item = dict(event, at=seq, pins=pins(event, evidence))
            if "threshold" in event:
                item["test"] = threshold(event["threshold"])
            run = progress.setdefault(k, [])
            progress[k] = (run + [item])[-3:]
            changes.append(dict(progress=k))
        else:
            if "scope_from" in event:
                base = items.get(event["scope_from"])
                check(base and "stale" not in base and "scope" in base and
                      not {"topic", "scope", "premises"}.intersection(event),
                      "scope_from requires a current keyed note and no competing scope")
                event = dict(event, topic=base["topic"], scope=base["scope"].copy())
                del event["scope_from"]
            item = entry(event, evidence, seq)
            k = item["id"]
            check(k not in seen, "use a fresh id for a revision")
            seen.add(k)
            if "replaces" in item:
                old = items.get(item["replaces"])
                check(old and old["kind"] == "offer", "can only replace a listed offer")
                retire(old["id"], item["effect"], k)
            items[k] = item
            changes.append(dict(add=k))
    state["ignored"] = [p for p in state["ignored"] if all(k in items for k in p)]
    for kind, cap in LIMIT.items():
        check(sum(x["kind"] == kind for x in items.values()) <= cap,
              f"retire or replace a {kind} before exceeding {cap}")
    return state, changes
