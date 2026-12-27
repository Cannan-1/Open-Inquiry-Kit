#!/usr/bin/env python3
"""Run from a clean copy of the kit with Python 3.10+ and no network."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/open-inquiry"
INSTALL = ROOT / "install.py"
JOURNAL = SKILL / "scripts/journal.py"
CLAIMS = SKILL / "scripts/claims.py"
PENDING = "RECOVERY_PENDING_CONFIRMATION"


def invoke(script, *args, good=True, inp=None):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, "-B", str(script), *map(str, args)], input=inp, env=env,
                       capture_output=True, text=True, encoding="utf-8", timeout=30)
    if (p.returncode == 0) != good:
        raise AssertionError((args, p.returncode, p.stdout, p.stderr))
    return p.stdout if good else p.stderr


def write(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")


def read(p):
    return json.loads(p.read_bytes())


class Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "local research"
        self.j = self.project / ".research-journal"
        self.f = self.project / "inquiry/claims.json"
        write(self.project / "problem-card.md", "Original problem")
        self.draft = read(SKILL / "assets/draft.template.json")
        self.draft.update(authorization="initial", budget="3 left", next="derive")

    def cli(self, *args, **kwargs):
        return invoke(JOURNAL, "--root", self.project, *args, **kwargs)

    def graph(self, *args, **kwargs):
        return invoke(CLAIMS, "--root", self.project, *args, **kwargs)

    def save(self, base, good=True, recover=False):
        extra = ["--confirm-recovery"] if recover else []
        return self.cli("save", "-", "--base", base, *extra, good=good, inp=json.dumps(self.draft))

    def two(self):
        self.save(0)
        self.draft.update(authorization="freeze now", next="deliver", budget="only reserve")
        self.save(1)

    def check_hold(self):
        self.assertIn(PENDING, self.cli("status"))
        self.assertIn(PENDING, self.cli("restore"))
        self.assertIn(PENDING, self.cli("restore"))
        self.assertIn(PENDING, self.cli("verify", good=False))
        self.assertIn(PENDING, self.save(1, good=False))
        self.assertNotIn("## Authorization\n\ninitial", (self.j / "STATE.md").read_text(encoding="utf-8"))
        self.assertEqual(self.save(1, recover=True).split()[0], "3")
        self.assertEqual(self.cli("verify").split()[0], "3")
        self.assertEqual((self.j / "HEAD").read_text().strip(), "3")

    def test_newest_missing_with_head(self):
        self.two()
        (self.j / "records/000000002.json").unlink()
        (self.j / "STATE.md").unlink()
        self.check_hold()

    def test_newest_missing_index_only(self):
        self.two()
        (self.j / "HEAD").unlink()
        (self.j / "records/000000002.json").unlink()
        self.check_hold()

    def test_real_legacy_amendment_loss(self):
        # Only the first three archived records are copied into this temporary project.
        old = ROOT / "validation/transfer/.research-journal"
        shutil.copytree(old / "objects", self.j / "objects")
        rec = self.j / "records"
        rec.mkdir()
        for i in range(1, 4):
            shutil.copyfile(old / "records" / f"{i:09d}.json", rec / f"{i:09d}.json")
        self.cli("restore")
        self.assertIn("UPDATE.md", (self.j / "STATE.md").read_text(encoding="utf-8"))
        (rec / "000000003.json").unlink()
        (self.j / "HEAD").unlink()
        self.assertIn(PENDING, self.cli("status"))
        self.assertIn(PENDING, self.cli("restore"))
        self.assertIn(PENDING, self.cli("verify", good=False))
        self.assertIn(PENDING, self.save(2, good=False))
        self.draft.update(authorization="fresh authorization with UPDATE.md", next="include corrected time units")
        # The generic draft names a different problem. Recovery does not grant a change of goal.
        self.assertIn("original target", self.save(2, recover=True, good=False))
        self.draft["problem"] = read(rec / "000000002.json")["record"]["problem"]
        self.assertEqual(self.save(2, recover=True).split()[0], "4")
        self.assertEqual(self.cli("verify").split()[0], "4")

    def test_missing_sole_record(self):
        self.save(0)
        (self.j / "records/000000001.json").unlink()
        for method in ["status", "verify", "restore"]:
            self.assertIn(PENDING, self.cli(method, good=False))
        self.assertIn(PENDING, self.save(0, good=False))

    def test_damaged_head_fails_closed(self):
        self.two()
        write(self.j / "HEAD", "truncated")
        self.assertIn(PENDING, self.cli("status", good=False))
        self.assertIn(PENDING, self.save(2, good=False))

    def test_gloss_and_unknown_states_rejected(self):
        for k, v in (("status", "PROVED candidate"), ("audit", "ok"), ("delivery", "DONE")):
            prev = self.draft[k]
            self.draft[k] = v
            self.assertIn(k, self.save(0, good=False))
            self.draft[k] = prev
        self.draft.update(status="PROVED", audit="DISPUTED")
        self.assertIn("disputed", self.save(0, good=False))

    def test_open_delivery(self):
        self.draft.update(delivery="DELIVERED", audit="SELF_CHECK")
        self.assertIn("stop_reason", self.save(0, good=False))
        self.draft["stop_reason"] = "Reserve reached. Further resolution requires a new measurement."
        self.save(0)
        self.assertIn("delivery: DELIVERED", self.cli("status"))
        self.assertIn("SELF_CHECK", self.cli("status"))

    def example(self):
        d = read(SKILL / "assets/claims.template.json")
        d["claims"].append(dict(d["claims"][1], id="R", depends_on=[]))
        d["claims"].append(dict(d["claims"][1], id="Top", depends_on=["Q", "R"]))
        d["target"] = "Top"
        for n in d["claims"]:
            n.pop("gap")
            rel = f"inquiry/{n['id']}.md"
            n.update(status="PROVED", audit="SELF_CHECK", evidence=[rel])
            write(self.project / rel, n["id"] + " proof")
        write(self.f, d)
        return d

    def test_template(self):
        write(self.f, read(SKILL / "assets/claims.template.json"))
        self.assertIn("OK", self.graph("check"))
        self.save(0)
        self.cli("verify")

    def test_transitive_evidence_and_unrelated_branch(self):
        self.example()
        self.assertIn("recheck", self.graph("check", good=False))
        self.assertIn("dependencies first", self.graph("ack", "Top", good=False))
        self.graph("ack", "L1", "Q", "R", "Top")
        self.assertIn("OK", self.graph("check"))
        self.assertEqual(self.graph("affected", "L1").strip(), "L1 Q Top")
        self.assertIn("must match", self.save(0, good=False))
        self.draft.update(status="PROVED", audit="SELF_CHECK")
        self.save(0)
        rec = read(self.j / "records/000000001.json")["record"]
        self.assertEqual(len(rec["evidence"]), 6)
        other = read(self.f)["claims"][2]["basis"]
        write(self.project / "inquiry/L1.md", "repaired lemma")
        self.assertIn("L1, Q, Top", self.graph("check", good=False))
        self.assertIn("recheck", self.save(1, good=False))
        self.assertIn("changed/missing evidence", self.cli("inspect"))
        self.cli("verify")
        self.graph("ack", "L1", "Q", "Top")
        self.assertEqual(read(self.f)["claims"][2]["basis"], other)
        self.save(1)
        self.f.unlink()
        self.assertIn("missing", self.save(2, good=False))

    def test_malformed_graph(self):
        for kind in ["cycle", "unknown", "duplicate", "conditional", "empirical", "open", "outside", "superseded"]:
            d = self.example()
            a, b = d["claims"][:2]
            if kind == "cycle":
                a["depends_on"] = ["Top"]
            if kind == "unknown":
                b["depends_on"] = ["missing"]
            if kind == "duplicate":
                b["id"] = "L1"
            if kind == "conditional":
                a.update(status="CONDITIONAL", extra="extra assumption")
            if kind == "empirical":
                a["status"] = "EMPIRICAL_SUPPORT"
            if kind == "open":
                a.update(status="OPEN", gap="unproved")
            if kind == "outside":
                write(self.project.parent / "out.md", "not evidence")
                a["evidence"] = ["../out.md"]
            if kind == "superseded":
                a.update(status="SUPERSEDED", replacement="L1")
            write(self.f, d)
            with self.subTest(kind=kind):
                self.assertIn("claims:", self.graph("ack", "L1", "Q", "R", "Top", good=False))

    def test_install_chinese_and_dry_run(self):
        target = self.project.parent / "new"
        invoke(INSTALL, target, "--diff", "--with-card")
        self.assertFalse(target.exists())
        invoke(INSTALL, target, "--lang", "zh", "--with-card")
        installed = target / ".agents/skills/open-inquiry"
        for name in ("scripts/render_pdf.py", "scripts/discussion.cjs", "assets/discussion.css", "references/pdf.md"):
            self.assertEqual((installed / name).read_bytes(), (SKILL / name).read_bytes())
        card = target / "problem-card.md"
        self.assertEqual(card.read_bytes(), (ROOT / "examples/problem-card.template.zh-CN.md").read_bytes())
        card.write_text("author revision", encoding="utf-8")
        invoke(INSTALL, target, "--upgrade", "--with-card")
        self.assertEqual(card.read_text(), "author revision")
        self.assertIn("relative", invoke(INSTALL, target, "--target", "../other", good=False))

    def test_skill_routes(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\nname: open-inquiry\ndescription: "))
        for p in SKILL.rglob("*.md"):
            for href in re.findall(r"\]\(([^)]+)\)", p.read_text(encoding="utf-8")):
                if not href.startswith(("http", "#")):
                    self.assertTrue((p.parent / href).is_file(), (p, href))
        for name in ("discovery", "persistence", "deepening", "writing", "claims", "state", "pdf"):
            self.assertIn(f"(references/{name}.md)", skill)
        for profile in ("Letter", "Positioning"):
            self.assertIn(f"(profiles/{profile}.md)", skill)


if __name__ == "__main__":
    unittest.main(verbosity=2)
