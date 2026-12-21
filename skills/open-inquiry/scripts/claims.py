#!/usr/bin/env python3
"""Check the scope, evidence and dependency graph of a research project."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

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


def analyze(root):
    root = root.resolve(strict=True)
    path = root / GRAPH
    if path.is_symlink() or path.resolve(strict=True) != path:
        raise ValueError("use a regular project-local claims.json")
    src = path.read_bytes()
    data = json.loads(src)
    if not isinstance(data, dict) or not isinstance(data.get("claims"), list):
        raise ValueError("claims must be a list")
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
        if n["status"] in DECIDED and not n["evidence"]:
            raise ValueError(f"{key} needs evidence")
        if n["status"] == "SUPERSEDED":
            require_text(n.get("replacement"), key + ".replacement")
        for rel in n["evidence"]:
            dest = (root / rel).resolve(strict=True)
            local = dest.relative_to(root)
            if (not dest.is_file() or local.parts[0].lower() == ".research-journal"
                    or dest == path or local.as_posix() != rel):
                raise ValueError(f"provide a canonical relative evidence file for {key}: {rel}")
            if rel not in files:
                files[rel] = file_digest(dest)
    target = require_text(data.get("target"), "target")
    if target not in nodes or nodes[target]["status"] == "SUPERSEDED":
        raise ValueError("target must be an active claim id")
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
            if n["status"] == "CONDITIONAL":
                allowed.add("CONDITIONAL")
            if n["status"] == "EMPIRICAL_SUPPORT":
                allowed.add("EMPIRICAL_SUPPORT")
            for dep in deps:
                if nodes[dep]["status"] not in allowed:
                    raise ValueError(f"{key} cannot rely on {dep} ({nodes[dep]['status']})")
        visiting.remove(key)
        body = {k: v for k, v in n.items() if k != "basis"}
        payload = [body, deps, {rel: files[rel] for rel in n["evidence"]}]
        code = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
        digests[key] = hashlib.sha256(code).hexdigest()
        needs = n["status"] in DECIDED or n["audit"] in ("SELF_CHECK", "INDEPENDENT") or "basis" in n
        if needs and n.get("basis") != digests[key] or stale.intersection(deps):
            stale.add(key)
        return digests[key]

    for key in nodes:
        visit(key)
    return data, nodes, digests, stale, files


def snapshot(root):
    data, nodes, _, stale, files = analyze(root)
    if stale:
        raise ValueError("recheck affected claims or reopen them: " + ", ".join(sorted(stale)))
    return nodes[data["target"]], files


def acknowledge(root, keys):
    data, nodes, digests, stale, files = analyze(root)
    for key in keys:
        if key not in nodes:
            raise ValueError(f"unknown claim {key}")
        outstanding = stale.intersection(nodes[key]["depends_on"])
        if outstanding:
            raise ValueError(f"acknowledge dependencies first: {sorted(outstanding)}")
        nodes[key]["basis"] = digests[key]
        stale.discard(key)
    path = root / GRAPH
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=".claims-")
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())
            stream.flush()
            os.fsync(stream.fileno())
        if file_digest(path) != files[GRAPH]:
            raise ValueError("claims.json changed while recording review")
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)
    print("Recorded current basis for", ", ".join(keys))
    if stale:
        print("Still requires review:", ", ".join(sorted(stale)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    subs = parser.add_subparsers(required=True, dest="action")
    subs.add_parser("check")
    subs.add_parser("affected").add_argument("id")
    subs.add_parser("ack", help="Bind reviewed claims to current inputs in dependency order").add_argument("ids", nargs="+")
    args = parser.parse_args()
    try:
        if args.action == "ack":
            acknowledge(args.root, args.ids)
        elif args.action == "check":
            target, files = snapshot(args.root)
            print("OK", target["id"], target["status"], target["audit"], len(files), "files including graph")
        else:
            _, nodes, order, _, _ = analyze(args.root)
            if args.id not in nodes:
                raise ValueError(f"unknown claim {args.id}")
            affected = {args.id}
            for key in order:
                if affected.intersection(nodes[key]["depends_on"]):
                    affected.add(key)
            print(" ".join(k for k in order if k in affected))
    except (ValueError, OSError, TypeError, KeyError, RecursionError) as exc:
        parser.exit(1, f"claims: {exc}\n")


if __name__ == "__main__":
    main()
