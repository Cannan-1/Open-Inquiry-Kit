#!/usr/bin/env python3
"""Check the scope, evidence and dependency graph of a research project."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))

STATUSES = ("OPEN", "PROVED", "REFUTED", "CONDITIONAL", "EMPIRICAL_SUPPORT", "SUPERSEDED")
AUDITS = ("PENDING", "SELF_CHECK", "INDEPENDENT", "DISPUTED")
DELIVERIES = ("WORKING", "DRAFT", "DELIVERED")
DECIDED = {"PROVED", "REFUTED", "CONDITIONAL", "EMPIRICAL_SUPPORT"}
GRAPH = "inquiry/claims.json"


def check_status(status, audit, delivery="WORKING"):
    for label, value, options in (("status", status, STATUSES), ("audit", audit, AUDITS),
                                  ("delivery", delivery, DELIVERIES)):
        if value not in options:
            raise ValueError(f"{label} must be one of {', '.join(options)}")
    if audit == "DISPUTED" and status in DECIDED:
        raise ValueError("reopen a disputed load-bearing claim or supply an independent argument")


def file_digest(path):
    h = hashlib.sha256()
    with path.open("rb") as fp:
        for block in iter(lambda: fp.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def require_text(x, label):
    if not isinstance(x, str) or not x.strip():
        raise ValueError(f"expected nonempty text for {label}")
    return x


def fingerprint(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def graph_version(data):
    version = data.get("schema", 1)
    if type(version) is not int or version not in (1, 2, 3):
        raise ValueError("expected claim schema 1 (legacy), 2 or 3")
    return version


def target_key(data):
    key = require_text(data.get("target"), "target")
    if data.get("original_target", key) != key:
        raise ValueError("keep target fixed and use active_target for a subproblem")
    return key


def anchor(n):
    return {k: n[k] for k in ("id", "statement", "assumptions")}


def validate_inference(n, nodes):
    """Check declared premises by exact label. Scientific entailment still needs review."""
    key = n["id"]
    deps = set(n["depends_on"])
    uses = n.get("uses", {})
    if not isinstance(uses, dict) or not set(uses) <= deps:
        raise ValueError(f"{key}.uses must refer to direct dependencies")
    held = set(n["assumptions"])
    if n["status"] == "CONDITIONAL":
        held.add(n["extra"])
    for dep in n["depends_on"]:
        src = nodes[dep]
        use = uses.get(dep, {})
        if not isinstance(use, dict) or set(use) - {"negated", "via"}:
            raise ValueError(f"bad use of {dep} by {key}")
        neg = src["status"] == "REFUTED"
        if use.get("negated", False) is not neg:
            raise ValueError(f"{key} must use {dep} with negated={neg}")
        if (neg and n["status"] == "PROVED" and n["statement"] == src["statement"]
                and set(n["assumptions"]) == set(src["assumptions"])):
            raise ValueError(f"{key} repeats the refuted statement of {dep}")
        needs = set(src["assumptions"])
        if src["status"] == "CONDITIONAL":
            needs.add(src["extra"])
        missing = needs - held
        via = use.get("via", {})
        if not isinstance(via, dict) or set(via) != missing:
            raise ValueError(f"{key} must discharge exactly {sorted(missing)} from {dep} via proved siblings")
        for prem, provider in via.items():
            if not isinstance(provider, str) or provider not in deps or provider == dep:
                raise ValueError(f"{key} needs a distinct direct provider for {prem}")
            witness = nodes[provider]
            if witness["status"] != "PROVED" or witness["statement"] != prem:
                raise ValueError(f"{provider} must prove {prem} exactly")
            if not set(witness["assumptions"]) <= held:
                raise ValueError(f"{provider} needs assumptions outside {key}. Derive an intermediate lemma.")


def bind_file(root, rel, role, files):
    require_text(rel, role)
    dest = (root / rel).resolve(strict=True)
    local = dest.relative_to(root)
    if (not dest.is_file() or local.parts[0].lower() == ".research-journal"
            or dest == root / GRAPH or local.as_posix() != rel):
        raise ValueError(f"provide a canonical project file for {role}: {rel}")
    if rel not in files:
        files[rel] = file_digest(dest)
    return dest


def route_analysis(root, data=None, raw=None):
    import routes
    root = root.resolve(strict=True)
    path = root / GRAPH
    if path.is_symlink() or path.resolve(strict=True) != path:
        raise ValueError("use a regular project-local claims.json")
    if raw is None:
        raw = path.read_bytes()
        data = json.loads(raw)
    if graph_version(data) != 3:
        raise ValueError("this command needs schema 3")
    return routes.analyze(SimpleNamespace(**globals()), root, data, {GRAPH: hashlib.sha256(raw).hexdigest()})


def analyze(root, strict=False, preview=False):
    root = root.resolve(strict=True)
    path = root / GRAPH
    if path.is_symlink() or path.resolve(strict=True) != path:
        raise ValueError("use a regular project-local claims.json")
    src = path.read_bytes()
    data = json.loads(src)
    if not isinstance(data, dict) or not isinstance(data.get("claims"), list):
        raise ValueError("claims must be a list")
    if graph_version(data) == 3:
        return route_analysis(root, data, src)[0]
    modern = graph_version(data) == 2
    strict = strict or modern or not (root / ".research-journal/records").is_dir()
    nodes, files = {}, {GRAPH: hashlib.sha256(src).hexdigest()}
    for n in data["claims"]:
        if not isinstance(n, dict):
            raise ValueError("each claim must be an object")
        key = require_text(n.get("id"), "id")
        if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_.-]*", key) or key in nodes:
            raise ValueError(f"bad or duplicate id {key}")
        nodes[key] = n
        require_text(n.get("statement"), key + ".statement")
        check_status(n.get("status"), n.get("audit"))
        for field in ("assumptions", "depends_on", "evidence"):
            seq = n.get(field)
            if not isinstance(seq, list):
                raise ValueError(f"{key}.{field} must be a list")
            for v in seq:
                require_text(v, key + "." + field)
            if len(set(seq)) != len(seq):
                raise ValueError(f"{key}.{field} has duplicates")
        if n["status"] == "OPEN":
            require_text(n.get("gap"), key + ".gap")
        if n["status"] == "CONDITIONAL":
            require_text(n.get("extra"), key + ".extra")
        if modern and "extra" in n and n["status"] != "CONDITIONAL":
            raise ValueError(f"{key} carries extra premises outside a conditional claim")
        if n["status"] in DECIDED and not n["evidence"]:
            raise ValueError(f"{key} needs evidence")
        if n["status"] == "SUPERSEDED":
            require_text(n.get("replacement"), key + ".replacement")
        if not modern and ("uses" in n or "review" in n):
            raise ValueError("uses and review require graph schema 2")
        for rel in n["evidence"]:
            bind_file(root, rel, key, files)
    target = target_key(data)
    for field, selected in [("target", target), ("active_target", data.get("active_target", target))]:
        if selected not in nodes or nodes[selected]["status"] == "SUPERSEDED":
            raise ValueError(f"{field} must be an active claim id")
    scientific = set(files)
    outputs = data.get("presentation", [])
    if not isinstance(outputs, list) or len(set(outputs)) != len(outputs):
        raise ValueError("presentation must list distinct files")
    if not modern and ("presentation" in data or "presentation_basis" in data):
        raise ValueError("presentation requires graph schema 2")
    for rel in outputs:
        if rel in scientific:
            raise ValueError(f"keep proof and presentation separate: {rel}")
        bind_file(root, rel, "presentation", files)
    digests, visiting, stale = {}, set(), set()

    def visit(key):
        if key not in nodes:
            raise ValueError(f"missing dependency {key}")
        if key in visiting:
            raise ValueError(f"cyclic dependency at {key}")
        if key in digests:
            return digests[key]
        visiting.add(key)
        n = nodes[key]
        deps = {k: visit(k) for k in n["depends_on"]}
        if n["status"] == "SUPERSEDED":
            next_key, seen = key, set()
            while nodes[next_key]["status"] == "SUPERSEDED":
                seen.add(next_key)
                next_key = nodes[next_key]["replacement"]
                if next_key not in nodes or next_key in seen:
                    raise ValueError(f"invalid replacement for {key}")
        if n["status"] in DECIDED:
            allowed = {"PROVED", "REFUTED"}
            if strict or n["status"] == "CONDITIONAL":
                allowed.add("CONDITIONAL")
            if n["status"] == "EMPIRICAL_SUPPORT":
                allowed.add("EMPIRICAL_SUPPORT")
            for dep in deps:
                if nodes[dep]["status"] not in allowed:
                    raise ValueError(f"{key} cannot rely on {dep} ({nodes[dep]['status']})")
            if strict:
                validate_inference(n, nodes)
        visiting.remove(key)
        body = {k: v for k, v in n.items() if k != "basis"}
        if modern:
            body.pop("audit", None)
            body.pop("review", None)
        payload = [body, deps, {rel: files[rel] for rel in n["evidence"]}]
        digests[key] = fingerprint(payload)
        if modern and not preview:
            receipt = n.get("review")
            if n["audit"] == "INDEPENDENT":
                if receipt in scientific or receipt in outputs:
                    raise ValueError(f"{key} needs a separate review file")
                doc = bind_file(root, receipt, key + ".review", files)
                review = json.loads(doc.read_bytes())
                if (not isinstance(review, dict) or review.get("claim") != key
                        or review.get("basis") != digests[key] or review.get("outcome") != "ACCEPTED"):
                    raise ValueError(f"{key} needs an accepted review of this basis")
                for field in ("reviewer", "exposure", "finding"):
                    require_text(review.get(field), key + ".review." + field)
            elif "review" in n:
                raise ValueError(f"archive old review separately before resetting {key}")
        needs = n["status"] in DECIDED or n["audit"] in ("SELF_CHECK", "INDEPENDENT") or "basis" in n
        if (needs and n.get("basis") != digests[key]) or stale.intersection(deps):
            stale.add(key)
        return digests[key]

    for key in nodes:
        visit(key)
    return data, nodes, digests, stale, files


def presentation_code(data, digests, files):
    return fingerprint([data["target"], digests, {rel: files[rel] for rel in data.get("presentation", [])}])


def snapshot(root, *, delivery=False, strict=False):
    data, nodes, digests, stale, files = analyze(root, strict=strict)
    if stale:
        raise ValueError("recheck affected claims or reopen them: " + ", ".join(sorted(stale)))
    if data.get("presentation") and data.get("presentation_basis") != presentation_code(data, digests, files):
        if delivery:
            raise ValueError("review presentation before delivery and run ack-presentation")
        print("Presentation changed. Check the wording and run ack-presentation.")
    if not data.get("presentation") and "presentation_basis" in data:
        raise ValueError("presentation files missing")
    return nodes[data["target"]], files, data


def acknowledge(root, keys=None):
    data, nodes, digests, stale, files = analyze(root)
    if keys is not None and graph_version(data) == 3:
        raise ValueError("review paths individually with propose and sign")
    if keys is None:
        if stale or not data.get("presentation"):
            raise ValueError("need current claims and a nonempty presentation list")
        data["presentation_basis"] = presentation_code(data, digests, files)
        keys = []
    for key in keys:
        if key not in nodes:
            raise ValueError(f"unknown claim {key}")
        outstanding = stale.intersection(nodes[key]["depends_on"])
        if outstanding:
            raise ValueError(f"acknowledge dependencies first: {sorted(outstanding)}")
        nodes[key]["basis"] = digests[key]
        stale.discard(key)
    commit_graph(root, data, files)
    print("Recorded current basis for", ", ".join(keys) if keys else "presentation")
    if stale:
        print("Still requires review:", ", ".join(sorted(stale)))


def commit_graph(root, data, files):
    path = root / GRAPH
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=".claims-")
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())
            stream.flush()
            os.fsync(stream.fileno())
        if any(file_digest(root / rel) != code for rel, code in files.items()):
            raise ValueError("inputs changed while recording review")
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    subs = parser.add_subparsers(required=True, dest="action")
    check = subs.add_parser("check")
    check.add_argument("--strict", action="store_true", help="Also check declared obligations in legacy graphs")
    check.add_argument("--delivery", action="store_true", help="Require a reviewed presentation")
    subs.add_parser("ack-presentation")
    subs.add_parser("basis").add_argument("id")
    subs.add_parser("affected").add_argument("id")
    subs.add_parser("ack", help="Bind reviewed claims to current inputs in dependency order").add_argument("ids", nargs="+")
    subs.add_parser("convert", help="Print a schema 3 preview. Review each proof before adoption.")
    subs.add_parser("paths", help="Report usable and unavailable proof paths")
    for op in ("propose", "sign"):
        cmd = subs.add_parser(op)
        cmd.add_argument("id")
        cmd.add_argument("proof")
        if op == "sign":
            cmd.add_argument("receipt")
        else:
            cmd.add_argument("--change")
    args = parser.parse_args()
    args.root = args.root.resolve()
    try:
        if args.action in ("convert", "paths", "sign", "propose"):
            import routes
        if args.action == "convert":
            routes.check_route(args.root, "schema3")
            raw = json.loads((args.root/GRAPH).read_bytes())
            if graph_version(raw) != 2:
                raise ValueError("convert requires a schema 2 source")
            print(json.dumps(routes.convert(raw), ensure_ascii=False, indent=2))
        elif args.action in ("paths","sign","propose"):
            analysis = route_analysis(args.root)
            (data, nodes, _, blocked, files), rows, deps = analysis
            if args.action == "paths":
                print(json.dumps({"blocked": sorted(blocked), "proofs": {
                    k: {p: {a:b for a,b in v.items() if a != "source"} for p,v in group.items()}
                    for k,group in rows.items()}}, ensure_ascii=False, indent=2))
            elif args.action == "propose":
                row = rows[args.id][args.proof]
                receipt = routes.proposal(args.id, args.proof, row, nodes[args.id]["audit"], args.change)
                print(json.dumps(receipt, ensure_ascii=False, indent=2))
            else:
                routes.sign(SimpleNamespace(**globals()), args.root, analysis, args.id, args.proof, args.receipt)
        elif args.action == "ack":
            acknowledge(args.root, args.ids)
        elif args.action == "ack-presentation":
            acknowledge(args.root)
        elif args.action == "basis":
            print(analyze(args.root, preview=True)[2][args.id])
        elif args.action == "check":
            target, files, data = snapshot(args.root, strict=args.strict, delivery=args.delivery)
            if graph_version(data) == 1:
                print("Legacy graph. Migrate to schema 2 for premise and review checks.")
            if (args.root / ".research-journal").is_dir():
                import importlib.util
                spec = importlib.util.spec_from_file_location("oik_journal", Path(__file__).with_name("journal.py"))
                journal = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(journal)
                journal.check_live_target(args.root, target, data)

            print("OK", target["id"], target["status"], target["audit"], len(files), "files including graph")
        else:
            # A stale receipt must not hide which claims now need review.
            data, nodes, order, _, _ = analyze(args.root, preview=True)
            edges = (route_analysis(args.root)[2] if graph_version(data)==3 else
                     {k:n["depends_on"] for k,n in nodes.items()})
            if args.id not in nodes:
                raise ValueError(f"unknown claim {args.id}")
            affected = {args.id}
            for key in order:
                if affected.intersection(edges[key]):
                    affected.add(key)
            print(" ".join(k for k in order if k in affected))
    except (ValueError, OSError, TypeError, KeyError, AttributeError, RecursionError) as exc:
        parser.exit(1, f"claims: {exc}\n")


if __name__ == "__main__":
    main()
