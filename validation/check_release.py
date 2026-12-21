#!/usr/bin/env python3
"""Check a distributed kit, the archived examples and a few finite calculations."""
from fractions import Fraction
from itertools import combinations
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/open-inquiry/scripts"
CASES = ROOT / "validation/v3"


def require(condition, description):
    if not condition:
        raise ValueError(description)


def manifest(base):
    seen = set()
    for line in (base / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        path = (base / rel).resolve(strict=True)
        require(path.is_relative_to(base) and path not in seen, f"Invalid manifest name {rel}")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"Changed file {rel}")
        seen.add(path)
    require(len(seen) > 0, "Empty manifest")
    print(base.name, len(seen), "listed files match")


def invoke(script, *args):
    return subprocess.run(
        [sys.executable, "-B", str(script), *map(str, args)],
        check=True, capture_output=True, text=True, encoding="utf-8",
        env=dict(os.environ, PYTHONUTF8="1"), timeout=30,
    ).stdout


def projects():
    expected = {"ordering": "PROVED", "records": "REFUTED", "sampler": "REFUTED", "evidence": "OPEN"}
    with tempfile.TemporaryDirectory() as tmp:
        for name, verdict in expected.items():
            p = Path(tmp) / name
            shutil.copytree(CASES / name, p)
            action = [SCRIPTS / "journal.py", "--root", p]
            invoke(*action, "verify")
            status = invoke(*action, "status").splitlines()
            for line in ["recovery_state: CLEAN", "status: " + verdict, "delivery: DELIVERED", "audit: SELF_CHECK"]:
                require(line in status, f"{name} lacks {line}")
            require("changed/missing evidence:" not in invoke(*action, "inspect"), name + " live mismatch")
            check = invoke(SCRIPTS / "claims.py", "--root", p, "check")
            require(" " + verdict + " SELF_CHECK " in check, name + " graph mismatch")
            if name == "ordering":
                recorded = (p / "inquiry/verification.txt").read_text(encoding="utf-8")
                require(invoke(p / "inquiry/verify.py").strip() == recorded.strip(), "Row check mismatch")
            print(name, verdict, "checkpoint, files and graph OK")
    revision = CASES / "revision"
    require(not (revision / ".research-journal").exists(), "Unexpected editing journal")
    note = (revision / "response.md").read_text(encoding="utf-8")
    for section in ("Abstract", "Introduction", "Discussion", "Conclusion"):
        require("## " + section in note, "Missing section " + section)


def finite_examples():
    changes = set()
    circular = set()
    for active in combinations(range(12), 6):
        x = [i in active for i in range(12)]
        n = sum(a != b for a, b in zip(x, x[1:]))
        changes.add(n)
        circular.add(n + (x[-1] != x[0]))
    require(changes == set(range(1, 12)), "Linear switch counts")
    require(circular == set(range(2, 13, 2)), "Circular switch counts")
    diff = {Fraction(a, 60) - Fraction(b, 40) for a in range(61) for b in range(41) if a+b == 55}
    require(diff == {Fraction(i-33, 24) for i in range(15, 56)}, "Feasible rates")
    require({8+i+j for i in range(6) for j in range(6)} == set(range(8, 19)), "Damage bounds")
    require(100 * (Fraction(48, 800) - Fraction(30, 600)) == 1, "Alert rates")
    print("924 balanced records, 41 rate differences, shipment bounds and alert units OK")


if __name__ == "__main__":
    manifest(ROOT)
    manifest(ROOT / "validation/transfer")
    projects()
    finite_examples()
    print("Release checks passed.")
