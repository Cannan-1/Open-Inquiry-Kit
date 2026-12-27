#!/usr/bin/env python3
"""A local project checkpoint journal for research status indexing and evidence verification.

Verification scope of `verify`:
- Checks that the highest-numbered checkpoint record in `.research-journal/records/` is intact
  (fails with RECOVERY_PENDING_CONFIRMATION if any newer checkpoint or its archived evidence is damaged).
- Checks the newest record's canonical JSON digest against its envelope SHA-256 and filename sequence.
- Checks every `inline` evidence blob referenced by that newest record against `.research-journal/objects/<sha256>`
  and validates `hash-only` evidence metadata (hex digest + non-negative size).
- Checks that `.research-journal/STATE.md` matches the exact rendered index of that newest valid record.
- Does NOT compare archived evidence against live working-tree files (use `inspect`), does NOT walk
  older historical records below the newest valid checkpoint, and does NOT validate scientific truth,
  external API quota, or defend against a malicious local writer.
"""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
from hashlib import sha256
import importlib.util
import re
import json
import os
from pathlib import Path
import sys
import tempfile

if os.name == "nt":
    import msvcrt
else:
    import fcntl

# Load the companion by its exact path, also when executed through runpy.
_spec = importlib.util.spec_from_file_location("open_inquiry_claims", Path(__file__).with_name("claims.py"))
claims = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(claims)


FIELDS = ("problem", "authorization", "assumptions", "status", "obstacle", "failed", "jobs", "budget", "next")
CONTROL_FIELDS = ("authorization", "budget", "next")
IGNORED_DIRS = {".git", ".agents", ".claude", ".research-journal", "__pycache__", ".pytest_cache", ".mypy_cache"}
CHUNK_SIZE = 1024 * 1024
PENDING_STATE = "RECOVERY_PENDING_CONFIRMATION"


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def digest(data):
    return sha256(data).hexdigest()


def digest_file(path):
    hasher = sha256()
    size = 0
    with path.open("rb") as stream:
        while chunk := stream.read(CHUNK_SIZE):
            hasher.update(chunk)
            size += len(chunk)
    return hasher.hexdigest(), size


def sync_dir(directory):
    if os.name == "nt":
        return  # Windows has no POSIX directory fsync. File buffers still use fsync.
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def replace(path, data):
    fd, name = tempfile.mkstemp(prefix=".pending-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
        sync_dir(path.parent)
    finally:
        Path(name).unlink(missing_ok=True)


def immutable(path, data):
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError(f"immutable record differs: {path}")
        return
    replace(path, data)


def store_object(path, expected_hash, data):
    if path.exists():
        existing = path.read_bytes()
        if existing == data:
            return
        if digest(existing) != expected_hash:
            print(f"repairing corrupted archived object {expected_hash}", file=sys.stderr)
            replace(path, data)
            return
        raise ValueError(f"immutable object collision: {path}")
    replace(path, data)


@contextmanager
def locked(root, save):
    journal = root / ".research-journal"
    if save:
        journal.mkdir(exist_ok=True)
        sync_dir(root)
    if os.name == "nt":
        # Byte-range locks may extend past EOF. Closing the descriptor releases the lock.
        fd = os.open(journal / ".writer.lock", os.O_CREAT | os.O_RDWR | os.O_BINARY, 0o600)
    else:
        fd = os.open(journal, os.O_RDONLY | os.O_DIRECTORY)
    try:
        if os.name == "nt":
            msvcrt.locking(fd, msvcrt.LK_LOCK, 1)
        else:
            fcntl.flock(fd, fcntl.LOCK_EX)
        if save:
            (journal / "records").mkdir(exist_ok=True)
            (journal / "objects").mkdir(exist_ok=True)
            sync_dir(journal)
        yield journal
    finally:
        os.close(fd)


def is_valid_hex64(value):
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)


def read_memory(journal, record):
    if not record or "memory_sha256" not in record:
        return None
    h = record["memory_sha256"]
    if not is_valid_hex64(h):
        raise ValueError("invalid memory reference")
    raw = (journal / "objects" / h).read_bytes()
    if digest(raw) != h:
        raise ValueError("damaged memory snapshot")
    data = json.loads(raw)
    if not isinstance(data, dict) or data.get("version") != 1:
        raise ValueError("unsupported memory snapshot")
    return data


def save_memory(journal, previous, new, draft, reset):
    if "memory_delta" not in draft and not (previous or {}).get("memory_sha256"):
        return
    import memory
    prior = None if reset else read_memory(journal, previous)
    files = {i["path"]: i["sha256"] for i in new["evidence"]}
    state, changes = memory.fold(prior, draft.get("memory_delta", []), files, new["sequence"])
    if changes:
        new["memory_changes"] = changes
    if reset:
        new["memory_reset"] = "target amendment or recovery"
    if state["items"]:
        raw = canonical(state)
        h = digest(raw)
        if not prior or h != previous["memory_sha256"]:
            store_object(journal / "objects" / h, h, raw)
        new["memory_sha256"] = h


def read_record(journal, path):
    envelope = json.loads(path.read_bytes())
    record = envelope["record"]
    if (digest(canonical(record)) != envelope["sha256"] or
            path.name != f"{record['sequence']:09d}.json"):
        raise ValueError("record checksum or sequence")
    if record.get("schema", 1) >= 3:
        claims.check_status(record["status"], record["audit"], record["delivery"])
        if record["status"] == "OPEN" and record["delivery"] == "DELIVERED":
            claims.require_text(record.get("stop_reason"), "stop_reason")
    if record.get("schema", 1) >= 4:
        anchor = record["target_anchor"]
        if record["graph_schema"] not in (0, 1, 2, 3) or bool(record["graph_schema"]) != bool(anchor):
            raise ValueError("inconsistent target anchor")
        if anchor:
            claims.require_text(anchor["id"], "original target")
            claims.require_text(anchor["statement"], "original statement")
            if not isinstance(anchor["assumptions"], list):
                raise ValueError("invalid original assumptions")
            claims.require_text(record["active_target"], "active target")
    read_memory(journal, record)
    checked = set()  # Only identical archive objects within this one read.
    for item in record["evidence"]:
        key = item["sha256"]
        if not is_valid_hex64(key):
            raise ValueError(f"invalid evidence digest: {item.get('path')}")
        stored = item.get("stored", "inline")
        if stored == "inline":
            if key in checked:
                continue
            checked.add(key)
            obj_path = journal / "objects" / key
            obj_digest, _ = digest_file(obj_path)
            if obj_digest != key:
                raise ValueError(f"invalid archived evidence: {item['path']}")
        elif stored == "hash-only":
            size = item.get("size")
            if not isinstance(size, int) or size < 0:
                raise ValueError(f"invalid hash-only evidence metadata: {item['path']}")
        else:
            raise ValueError(f"unknown evidence storage mode {stored!r}: {item['path']}")
    return record, envelope["sha256"]


def high_water(journal, history):
    """Compare independent evidence of the newest committed or previously seen sequence."""
    nums = [int(p.stem) for p in history]
    marker = journal / "HEAD"
    if marker.exists():
        raw = marker.read_bytes().strip()
        if not re.fullmatch(rb"[0-9]{1,18}", raw) or int(raw) == 0:
            raise ValueError(f"{PENDING_STATE}: unreadable HEAD, preserve the journal and verify live authority")
        nums.append(int(raw))
    index = journal / "STATE.md"
    if index.is_file():
        with index.open("rb") as stream:
            first = stream.readline(128)
        prior = re.match(rb"# Research checkpoint ([0-9]{1,18})(?:\s|$)", first)
        if prior:
            nums.append(int(prior.group(1)))
    return max(nums, default=0)


def publish_head(journal, n):
    replace(journal / "HEAD", f"{n}\n".encode("ascii"))


def inspect_records(journal):
    records_dir = journal / "records"
    history = sorted((p for p in records_dir.glob("*.json") if re.fullmatch(r"[0-9]{1,18}", p.stem)),
                     key=lambda p: int(p.stem), reverse=True)
    highest = high_water(journal, history)
    skipped = []
    if highest and (not history or highest > int(history[0].stem)):
        skipped.append({"file": f"{highest:09d}.json", "error": "previously observed newer record is missing"})
    for path in history:
        try:
            record, key = read_record(journal, path)
            return record, key, history, skipped
        except (OSError, ValueError, TypeError, KeyError) as error:
            print(f"skipping damaged checkpoint {path.name}: {error}", file=sys.stderr)
            skipped.append({"file": path.name, "error": str(error)})
    if history or highest:
        raise ValueError(f"{PENDING_STATE}: no intact checkpoint. Preserve the journal and verify live authority")
    return None, None, history, skipped


def format_evidence_line(item):
    if item.get("stored", "inline") == "hash-only":
        mib = item["size"] / (1024 * 1024)
        return f"- {item['path']} · {item['sha256']} (hash-only, {mib:.2f} MiB)\n"
    return f"- {item['path']} · {item['sha256']}\n"


def format_skipped_summary(skipped):
    return "; ".join(f"{item['file']} ({item['error']})" for item in skipped)


def index_bytes(record, key, skipped=()):
    fields_to_show = FIELDS
    if record.get("schema", 1) >= 3:
        fields_to_show = FIELDS[:4] + ("audit", "delivery") + FIELDS[4:]
        if record.get("stop_reason"):
            fields_to_show += ("stop_reason",)
    evidence = ""
    if record.get("schema", 1) >= 2:
        evidence = "\n## Evidence\n\n" + "".join(
            format_evidence_line(item) for item in record["evidence"])

    if record.get("schema", 1) >= 4:
        if record.get("target_anchor"):
            a = record["target_anchor"]
            evidence = (f"\n## Original target {a['id']} (working on {record['active_target']})\n\n"
                        + a["statement"] + "\n" + evidence)
        if record.get("target_amendment"):
            evidence += f"\nTarget amendment: {record['target_amendment']}\n"
    if skipped:
        damaged_lines = "".join(f"- {item['file']}: {item['error']}\n" for item in skipped)
        hold_note = (
            f"[{PENDING_STATE}] Newer checkpoint(s) are damaged. Older scientific evidence from "
            f"checkpoint {record['sequence']} is readable below, but older authorization, budget, "
            f"and next-step instructions are SUSPENDED and must NOT be treated as active.\n\n"
            f"Damaged newer checkpoint(s):\n{damaged_lines}\n"
            "Required action: re-verify live user authorization, actual remaining budget, and next "
            f"step (run `inspect` and check workspace files / amendments), then save a new checkpoint "
            f"with `--base {record['sequence']} --confirm-recovery`.\n"
        )
        active_fields = []
        for name in fields_to_show:
            if name in CONTROL_FIELDS:
                val = (
                    f"[SUSPENDED — {PENDING_STATE}] Do not reuse checkpoint {record['sequence']} "
                    f"{name} as active until re-confirmed."
                )
            else:
                val = record[name]
            active_fields.append(f"\n## {name.capitalize()}\n\n{val}\n")
        archived_ref = (
            f"\n## Archived Pre-Damage Reference (Checkpoint {record['sequence']} — NOT ACTIVE)\n\n"
            + "".join(f"- **{name.capitalize()} (historical only)**: {record[name]}\n" for name in CONTROL_FIELDS)
        )
        return (
            f"# Research checkpoint {record['sequence']} ({PENDING_STATE})\n\n"
            f"{record['utc']} · SHA-256 {key}\n\n"
            f"## Recovery Hold\n\n{hold_note}"
            f"{''.join(active_fields)}{evidence}{archived_ref}"
        ).encode("utf-8")

    fields = "".join(f"\n## {name.capitalize()}\n\n{record[name]}\n" for name in fields_to_show)
    recovery_note = ""
    recovered = record.get("recovered_from_damage")
    if recovered:
        recovery_note = "\n## Recovery Audit\n\nConfirmed recovery superseding damaged checkpoint(s):\n" + "".join(
            f"- {item['file']}: {item['error']}\n" for item in recovered
        )
    return (f"# Research checkpoint {record['sequence']}\n\n"
            f"{record['utc']} · SHA-256 {key}\n{fields}{evidence}{recovery_note}").encode("utf-8")


def publish_index(journal, record, key, skipped=()):
    replace(journal / "STATE.md", index_bytes(record, key, skipped))


def load_draft(root, draft_arg):
    if str(draft_arg) == "-":
        raw = sys.stdin.buffer.read()
        if not raw.strip():
            raise ValueError("empty draft on stdin")
        return json.loads(raw)
    draft_path = draft_arg if draft_arg.is_absolute() else root / draft_arg
    return json.loads(draft_path.read_bytes())


def previous_goal(journal, previous):
    """Recover the original id, statement and hypotheses, including a 3.0 checkpoint."""
    if not previous:
        return None, 0
    if previous.get("schema", 1) >= 4:
        return previous["target_anchor"], previous["graph_schema"]
    entry = next((x for x in previous["evidence"] if x["path"] == claims.GRAPH), None)
    if entry is None:
        return None, 0
    if entry.get("stored") == "hash-only":
        return None, -1
    data = json.loads((journal / "objects" / entry["sha256"]).read_bytes())
    original = claims.target_key(data)
    node = next((n for n in data["claims"] if n["id"] == original), None)
    if not node:
        raise ValueError("no original target in archived graph")
    return claims.anchor(node), claims.graph_version(data)


def target_changed(journal, previous, node, data, problem):
    if not previous:
        return False
    old, version = previous_goal(journal, previous)
    if version and not node:
        raise ValueError("previously recorded claims.json is missing, reconcile it before saving")
    if version >= 2 and claims.graph_version(data) < version:
        raise ValueError("cannot downgrade claim schema")
    return (previous["problem"] != problem or version == -1
            or (old is not None and old != claims.anchor(node)))


def check_live_target(root, target, data):
    with locked(root.resolve(strict=True), save=False) as journal:
        previous, _, _, skipped = inspect_records(journal)
        if skipped:
            raise ValueError(PENDING_STATE)
        if previous and target_changed(journal, previous, target, data, previous["problem"]):
            raise ValueError("changed original target or unavailable legacy anchor. Reconcile before save.")


def run(args):
    root = args.root.resolve(strict=True)
    if args.command == "status":
        journal = root / ".research-journal"
        if not journal.is_dir():
            print("uninitialized")
            return
        with locked(root, save=False) as journal:
            record, key, _, skipped = inspect_records(journal)
            if record is None:
                print("uninitialized")
                return
            index = journal / "STATE.md"
            index_ok = index.is_file() and index.read_bytes() == index_bytes(record, key, skipped)
            if skipped:
                index_state = f"ok ({PENDING_STATE})" if index_ok else "stale (run restore)"
                print(f"recovery_state: {PENDING_STATE}")
                print(f"damaged_newer_records: {format_skipped_summary(skipped)}")
                print(f"fallback_evidence_sequence: {record['sequence']}")
                print(f"utc: {record['utc']}")
                print(f"sha256: {key}")
                print(f"index: {index_state}")
                print(f"status: {record['status']}")
                print("authorization: SUSPENDED (re-confirm before continuing)")
                print("budget: SUSPENDED (re-confirm before continuing)")
                print("next: SUSPENDED (re-confirm before continuing)")
                print(f"action: inspect live workspace, re-confirm authorization/budget/next, then save --base {record['sequence']} --confirm-recovery")
            else:
                index_state = "ok" if index_ok else "stale (run restore)"
                print("recovery_state: CLEAN")
                print(f"sequence: {record['sequence']}")
                print(f"utc: {record['utc']}")
                print(f"sha256: {key}")
                print(f"index: {index_state}")
                print(f"status: {record['status']}")
                if record.get("schema", 1) >= 3:
                    print(f"audit: {record['audit']}")
                    print(f"delivery: {record['delivery']}")
                if record.get("target_anchor"):
                    print("original_target:", record["target_anchor"]["id"])
                    print("active_target:", record["active_target"])
                print(f"next: {record['next']}")
            return

    with locked(root, args.command == "save") as journal:
        record, key, history, skipped = inspect_records(journal)
        index = journal / "STATE.md"
        if args.command == "restore":
            if record is None:
                raise ValueError("no checkpoint to restore")
            publish_head(journal, high_water(journal, history))
            publish_index(journal, record, key, skipped)
            if skipped:
                print(f"{record['sequence']} {record['utc']} {key} {PENDING_STATE}")
            else:
                print(f"{record['sequence']} {record['utc']} {key}")
            return

        if record is not None and (not index.is_file() or
                                   index.read_bytes() != index_bytes(record, key, skipped)):
            raise ValueError("missing or stale index: run restore")

        if args.command == "verify":
            if record is None:
                raise ValueError("empty journal")
            if skipped:
                raise ValueError(
                    f"{PENDING_STATE}: newer checkpoint(s) damaged ({format_skipped_summary(skipped)}); "
                    f"re-confirm live authorization, remaining budget, and next step, then save with "
                    f"--base {record['sequence']} --confirm-recovery"
                )
            print(f"{record['sequence']} {record['utc']} {key}")
            return

        if args.command == "save":
            previous = record["sequence"] if record else 0
            if args.base != previous:
                raise ValueError(f"stale base {args.base}; current base is {previous}")
            if skipped and not args.confirm_recovery:
                raise ValueError(
                    f"{PENDING_STATE}: newer checkpoint(s) damaged ({format_skipped_summary(skipped)}); "
                    "older authorization, budget, and next step cannot be resumed automatically. "
                    "Re-verify live authorization, remaining budget, and next step, then pass --confirm-recovery"
                )
            draft = load_draft(root, args.draft)
            if not isinstance(draft, dict) or any(not isinstance(draft.get(name), str) or not draft[name].strip()
                   for name in FIELDS):
                raise ValueError("provide nonempty strings for: " + ", ".join(FIELDS))
            paths = draft.get("evidence")
            if not isinstance(paths, list) or not paths:
                raise ValueError("provide a list of evidence paths")
            audit, delivery = draft.get("audit", "PENDING"), draft.get("delivery", "WORKING")
            claims.check_status(draft["status"], audit, delivery)
            stop_reason = draft.get("stop_reason")
            if stop_reason is not None or (draft["status"] == "OPEN" and delivery == "DELIVERED"):
                claims.require_text(stop_reason, "stop_reason for an unresolved delivery")
            if not all(isinstance(p, str) for p in paths):
                raise ValueError("evidence must contain project-relative filenames")
            graph_files, graph_data, target_node = {}, None, None
            graph_path = root / claims.GRAPH
            if graph_path.exists():
                target_node, graph_files, graph_data = claims.snapshot(root, delivery=delivery == "DELIVERED")
                if claims.graph_version(graph_data) == 1:
                    _, prior_schema = previous_goal(journal, record)
                    if not prior_schema:
                        raise ValueError("new claim graphs require schema 2 or 3")
                if (target_node["status"], target_node["audit"]) != (draft["status"], audit):
                    raise ValueError("draft status and audit must match the target in claims.json")
            if (graph_data is None or claims.graph_version(graph_data) == 1) and (
                    audit == "INDEPENDENT" or (graph_data and any(
                        n["audit"] == "INDEPENDENT" for n in graph_data["claims"]))):
                raise ValueError("new independent review saves require a modern graph and receipt")
            amendment = getattr(args, "amend_target", None)
            changed = target_changed(journal, record, target_node, graph_data, draft["problem"])
            if changed and not amendment:
                raise ValueError("original target changed or legacy target unavailable. Use --amend-target FILE "
                                 "only for an authorized revision, or restore the original goal.")
            if amendment and not changed:
                raise ValueError("no target amendment needed")
            amended = {}
            if amendment:
                note = claims.bind_file(root, amendment, "target amendment", amended)
                claims.require_text(note.read_text(encoding="utf-8-sig"), "target amendment")
                if any(x["sha256"] == amended[amendment] for x in record["evidence"]):
                    raise ValueError("supply a new target amendment with the author's decision")
                if amendment in graph_files:
                    raise ValueError("use a separate target amendment")
            # Continuity and editing notes belong to the journal, outside scientific fingerprints.
            if (root / "inquiry/route.json").exists() or (root / "inquiry/route.json").is_symlink():
                from routes import check_route, ROUTE
                route = check_route(root, "journal")
                paths.extend([ROUTE, route["approval_file"]])
            for extra in ("inquiry/focus.json", "inquiry/scope.json"):
                if (root / extra).is_file() and extra not in paths:
                    paths.append(extra)
            paths = list(dict.fromkeys([*paths, *graph_files, *amended]))
            graph_files.update(amended)
            max_inline_bytes = int(args.max_inline_mb * 1024 * 1024)
            if max_inline_bytes < 0:
                raise ValueError("--max-inline-mb must be non-negative")
            evidence = []
            for rel in paths:
                if not isinstance(rel, str) or not rel.strip():
                    raise ValueError("evidence entries must be nonempty relative path strings")
                source = (root / rel).resolve(strict=True)
                relative = source.relative_to(root)
                if Path(rel).is_absolute() or not relative.parts or relative.parts[0].lower() == journal.name:
                    raise ValueError(f"expected a project evidence path: {rel}")
                if not source.is_file():
                    raise ValueError(f"evidence path is not a regular file: {rel}")
                obj, size = digest_file(source)
                if rel in graph_files and obj != graph_files[rel]:
                    raise ValueError(f"claim evidence changed during save: {rel}")
                if rel != amendment and (args.hash_only or size > max_inline_bytes):
                    evidence.append({
                        "path": relative.as_posix(),
                        "sha256": obj,
                        "stored": "hash-only",
                        "size": size,
                    })
                else:
                    data = source.read_bytes()
                    if digest(data) != obj:
                        raise ValueError(f"evidence changed during save: {rel}")
                    store_object(journal / "objects" / obj, obj, data)
                    evidence.append({"path": relative.as_posix(), "sha256": obj})
            last = high_water(journal, history)
            prior_record = record
            record = {name: draft[name] for name in FIELDS}
            if stop_reason:
                record["stop_reason"] = stop_reason
            if amendment:
                record["target_amendment"] = amendment
            record.update(schema=4, audit=audit, delivery=delivery,
                          target_anchor=claims.anchor(target_node) if target_node else None,
                          active_target=graph_data.get("active_target", target_node["id"]) if target_node else None,
                          graph_schema=claims.graph_version(graph_data) if graph_data else 0,
                          sequence=last + 1, parent_sha256=key, evidence=evidence,
                          utc=datetime.now(timezone.utc).isoformat(timespec="microseconds"))
            if skipped:
                record["recovered_from_damage"] = skipped
            save_memory(journal, prior_record, record, draft, bool(amendment or skipped))
            key = digest(canonical(record))
            target = journal / "records" / f"{record['sequence']:09d}.json"
            immutable(target, canonical({"record": record, "sha256": key}))
            publish_head(journal, record["sequence"])
            publish_index(journal, record, key, skipped=())
            print(f"{record['sequence']} {record['utc']} {key}")
            return

        if record is None:
            raise ValueError("empty journal")

        if args.command == "inspect":
            if skipped:
                print(
                    f"WARNING: {PENDING_STATE}: newer checkpoint(s) damaged ({format_skipped_summary(skipped)}); "
                    "older authorization, budget, and next step are suspended"
                )
            archived = {item["path"]: item for item in record["evidence"]}
            for rel, item in archived.items():
                p = root / rel
                if not p.is_file() or digest_file(p)[0] != item["sha256"]:
                    print(f"changed/missing evidence: {rel}")
            since = datetime.fromisoformat(record["utc"]).timestamp()
            for base, dirs, files in os.walk(root):
                dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]
                for name in sorted(files):
                    path = Path(base) / name
                    if not path.is_symlink() and path.is_file() and path.stat().st_mtime >= since:
                        print(f"post-checkpoint candidate: {path.relative_to(root).as_posix()}")
            suffix = f" {PENDING_STATE}" if skipped else ""
            print(f"{record['sequence']} {record['utc']} {key}{suffix}")


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--root", required=True, type=Path, help="Research project root directory.")
    commands = parser.add_subparsers(dest="command", required=True)
    save = commands.add_parser("save", help="Save an immutable checkpoint from a JSON file or '-' for stdin.")
    save.add_argument("draft", type=Path, help="Path to draft JSON file, or '-' to read from stdin.")
    save.add_argument("--base", type=int, required=True, help="Expected current checkpoint sequence (0 for first save).")
    save.add_argument("--max-inline-mb", type=float, default=10.0,
                      help="Archive full bytes up to this size in MiB; larger files are stored hash-only (default: 10).")
    save.add_argument("--hash-only", action="store_true",
                      help="Record evidence digests and sizes without copying file bytes into objects/.")
    save.add_argument("--amend-target", metavar="FILE",
                      help="Archive a new local note documenting an explicitly authorized target revision")
    save.add_argument("--confirm-recovery", action="store_true",
                      help="Acknowledge damaged newer checkpoint(s) after re-confirming live authorization, budget, and next step.")
    commands.add_parser("status", help="Show checkpoint and recovery status without failing on an uninitialized project.")
    commands.add_parser("inspect", help="Check live evidence divergence and post-checkpoint files.")
    commands.add_parser(
        "verify",
        help="Verify newest checkpoint integrity, its archived evidence blobs, STATE.md match, and absence of unconfirmed newer damage.",
    )
    commands.add_parser(
        "restore",
        help="Rebuild STATE.md from the newest intact checkpoint; enters RECOVERY_PENDING_CONFIRMATION if newer checkpoint(s) are damaged.",
    )
    try:
        run(parser.parse_args())
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError) as error:
        parser.exit(1, f"research journal: {error}\n")


if __name__ == "__main__":
    main()
