#!/usr/bin/env python3
"""A local POSIX checkpoint journal for research status indexing and evidence verification.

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
import json
import os
from pathlib import Path
import sys
import tempfile

try:
    import fcntl
except ImportError:  # pragma: no cover - Windows non-POSIX guard
    fcntl = None


FIELDS = ("problem", "authorization", "assumptions", "status", "obstacle", "failed", "jobs", "budget", "next")
CONTROL_FIELDS = ("authorization", "budget", "next")
IGNORED_DIRS = {".git", ".agents", ".claude", ".research-journal", "__pycache__", ".pytest_cache", ".mypy_cache"}
CHUNK_SIZE = 1024 * 1024
PENDING_STATE = "RECOVERY_PENDING_CONFIRMATION"


def ensure_posix():
    if fcntl is None or not hasattr(os, "O_DIRECTORY"):
        raise ValueError("journal.py requires a POSIX environment (WSL, Linux, or macOS)")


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
    ensure_posix()
    journal = root / ".research-journal"
    if save:
        journal.mkdir(exist_ok=True)
        sync_dir(root)
    fd = os.open(journal, os.O_RDONLY | os.O_DIRECTORY)
    try:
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


def record_sequence(path):
    """Return the sequence encoded by a canonical record filename, else None."""
    stem = path.stem
    if not (stem.isascii() and stem.isdigit()):
        return None
    sequence = int(stem)
    return sequence if f"{sequence:09d}" == stem else None


def read_record(journal, path):
    envelope = json.loads(path.read_bytes())
    record = envelope["record"]
    if (digest(canonical(record)) != envelope["sha256"] or
            path.name != f"{record['sequence']:09d}.json"):
        raise ValueError("record checksum or sequence")
    for item in record["evidence"]:
        key = item["sha256"]
        if not is_valid_hex64(key):
            raise ValueError(f"invalid evidence digest: {item.get('path')}")
        stored = item.get("stored", "inline")
        if stored == "inline":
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


def inspect_records(journal):
    records_dir = journal / "records"
    if not records_dir.is_dir():
        return None, None, [], []
    history = [path for path in records_dir.iterdir()
               if path.is_file() and record_sequence(path) is not None]
    history.sort(key=record_sequence, reverse=True)
    skipped = []
    for path in history:
        try:
            record, key = read_record(journal, path)
            return record, key, history, skipped
        except (OSError, ValueError, TypeError, KeyError) as error:
            print(f"skipping damaged checkpoint {path.name}: {error}", file=sys.stderr)
            skipped.append({"file": path.name, "error": str(error)})
    if history:
        raise ValueError("no intact checkpoint and associated evidence found")
    return None, None, history, skipped


def format_evidence_line(item):
    if item.get("stored", "inline") == "hash-only":
        mib = item["size"] / (1024 * 1024)
        return f"- {item['path']} · {item['sha256']} (hash-only, {mib:.2f} MiB)\n"
    return f"- {item['path']} · {item['sha256']}\n"


def format_skipped_summary(skipped):
    return "; ".join(f"{item['file']} ({item['error']})" for item in skipped)


def index_bytes(record, key, skipped=()):
    evidence = ""
    if record.get("schema", 1) >= 2:
        evidence = "\n## Evidence\n\n" + "".join(
            format_evidence_line(item) for item in record["evidence"])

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
        for name in FIELDS:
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

    fields = "".join(f"\n## {name.capitalize()}\n\n{record[name]}\n" for name in FIELDS)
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
        draft = json.loads(raw)
    else:
        draft_path = draft_arg if draft_arg.is_absolute() else root / draft_arg
        draft = json.loads(draft_path.read_bytes())
    if not isinstance(draft, dict):
        raise ValueError("draft must be a JSON object")
    return draft


def run(args):
    root = args.root.resolve(strict=True)
    if args.command == "status":
        ensure_posix()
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
                print(f"next: {record['next']}")
            return

    if args.command != "save" and not (root / ".research-journal").is_dir():
        raise ValueError("no checkpoint to restore" if args.command == "restore" else "empty journal")

    with locked(root, args.command == "save") as journal:
        record, key, history, skipped = inspect_records(journal)
        index = journal / "STATE.md"
        if args.command == "restore":
            if record is None:
                raise ValueError("no checkpoint to restore")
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
            if any(not isinstance(draft.get(name), str) or not draft[name].strip()
                   for name in FIELDS):
                raise ValueError("provide nonempty strings for: " + ", ".join(FIELDS))
            paths = draft.get("evidence")
            if not isinstance(paths, list) or not paths:
                raise ValueError("provide a list of evidence paths")
            try:
                max_inline_bytes = int(args.max_inline_mb * 1024 * 1024)
            except (OverflowError, ValueError):
                raise ValueError("--max-inline-mb must be a finite number") from None
            if max_inline_bytes < 0:
                raise ValueError("--max-inline-mb must be non-negative")
            evidence = []
            for rel in paths:
                if not isinstance(rel, str) or not rel.strip():
                    raise ValueError("evidence entries must be nonempty relative path strings")
                source = (root / rel).resolve(strict=True)
                relative = source.relative_to(root)
                if Path(rel).is_absolute() or relative.parts[0] == journal.name:
                    raise ValueError(f"expected a project evidence path: {rel}")
                if not source.is_file():
                    raise ValueError(f"evidence path is not a regular file: {rel}")
                obj, size = digest_file(source)
                if args.hash_only or size > max_inline_bytes:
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
            last = max((record_sequence(p) for p in history), default=0)
            record = {name: draft[name] for name in FIELDS}
            record.update(schema=2, sequence=last + 1, parent_sha256=key, evidence=evidence,
                          utc=datetime.now(timezone.utc).isoformat(timespec="microseconds"))
            if skipped:
                record["recovered_from_damage"] = skipped
            key = digest(canonical(record))
            target = journal / "records" / f"{record['sequence']:09d}.json"
            immutable(target, canonical({"record": record, "sha256": key}))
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
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"research journal: {error}\n")


if __name__ == "__main__":
    main()
