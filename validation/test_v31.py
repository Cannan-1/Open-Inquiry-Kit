"""Exercise both new workflows and migration on isolated copies. No network or model."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from test_v3 import CLAIMS, JOURNAL, ROOT, SKILL, invoke, read, write


def claim(i, statement, assumptions=(), deps=(), verdict="PROVED", **fields):
    return dict(id=i, statement=statement, assumptions=list(assumptions),
                depends_on=list(deps), status=verdict, audit="SELF_CHECK",
                evidence=["proof.md"], **fields)


class Contracts(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p = Path(tmp.name) / "paper"
        self.f = self.p / "inquiry/claims.json"
        self.d = read(SKILL / "assets/draft.template.json")
        self.d.update(problem="For x = 2, show x > 0.", status="PROVED", audit="SELF_CHECK")
        self.q = claim("Q", "x > 0", ["x = 2"], ["L", "A"], uses={"L": {"via": {"x > 1": "A"}}})
        self.a = claim("A", "x > 1", ["x = 2"])
        self.l = claim("L", "x > 0", verdict="CONDITIONAL", extra="x > 1")
        self.g = dict(schema=2, target="Q", claims=[self.l, self.a, self.q])

    def start(self):
        write(self.p / "problem-card.md", self.d["problem"])
        write(self.p / "proof.md", "2 > 1. From x > 1 and 1 > 0, transitivity gives x > 0.")
        write(self.f, self.g)

    def cli(self, *args, **kw):
        return invoke(CLAIMS, "--root", self.p, *args, **kw)

    def journal(self, *args, **kw):
        return invoke(JOURNAL, "--root", self.p, *args, **kw)

    def save(self, n, *extra, good=True):
        return self.journal("save", "-", "--base", n, *extra, good=good, inp=json.dumps(self.d))

    def test_real_legacy_goal_swap(self):
        shutil.copytree(ROOT / "validation/v3/evidence", self.p)
        old = read(self.p / ".research-journal/records/000000002.json")["record"]
        self.d.update({k: old[k] for k in self.d if k != "evidence"})
        self.d.update(stop_reason=old["stop_reason"])
        g = read(self.f)
        g["active_target"] = "R"
        write(self.f, g)
        self.assertIn("Q OPEN", self.cli("check"))
        g["target"] = "R"
        write(self.f, g)
        self.d["status"] = "PROVED"
        self.assertIn("original target", self.cli("check", good=False))
        self.assertIn("original target", self.save(2, good=False))
        self.assertEqual(self.journal("verify").split()[0], "2")
        self.assertIn("original target", self.save(2, "--confirm-recovery", good=False))

    def test_working_lemma_and_author_revision(self):
        self.g["active_target"] = "L"
        self.start()
        self.cli("ack", "L", "A", "Q")
        self.save(0, "--hash-only")
        status = self.journal("status")
        self.assertIn("original_target: Q", status)
        self.assertIn("active_target: L", status)
        self.g = read(self.f)
        self.g["target"] = "A"
        write(self.f, self.g)
        self.assertIn("original target", self.save(1, good=False))
        write(self.p / "change.md", "  ")
        self.save(1, "--amend-target", "change.md", good=False)
        write(self.p / "change.md", "Author now requests the first inequality x > 1 only.")
        self.d["problem"] = "For x = 2, show x > 1."
        self.save(1, "--amend-target", "change.md", "--hash-only")
        self.journal("verify")
        r = read(self.p / ".research-journal/records/000000002.json")["record"]
        self.assertEqual(r["target_anchor"]["id"], "A")
        self.assertTrue(any(e["path"] == "change.md" and e.get("stored","inline") == "inline" for e in r["evidence"]))
        self.cli("check")

    def test_same_id_changed_scope(self):
        self.start()
        self.cli("ack", "L", "A", "Q")
        self.save(0)
        self.q["statement"] = "x >= 0"
        write(self.f, self.g)
        self.cli("ack", "L", "A", "Q")
        self.assertIn("original target", self.save(1, good=False))
        self.q["statement"] = "x > 0"
        self.q["assumptions"].append("x is rational")
        write(self.f, self.g)
        self.cli("ack", "L", "A", "Q")
        self.assertIn("original target", self.save(1, good=False))

    def test_no_graph_and_bad_active_id(self):
        write(self.p / "problem-card.md", self.d["problem"])
        self.save(0)
        self.d["problem"] = "A different goal"
        self.assertIn("original target", self.save(1, good=False))
        self.g["active_target"] = "nonexistent"
        self.start()
        self.assertIn("active_target", self.cli("check", good=False))

    def test_discharge_and_missing_assumption(self):
        self.start()
        self.cli("ack", "L", "A", "Q")
        self.assertIn("Q PROVED", self.cli("check"))
        self.q.pop("uses")
        write(self.f, self.g)
        self.assertIn("discharge", self.cli("ack", "L", "A", "Q", good=False))
        self.l.pop("extra")
        self.l.update(status="PROVED", assumptions=["x > 1"])
        write(self.f, self.g)
        self.assertIn("discharge", self.cli("ack", "L", "A", "Q", good=False))

    def test_bad_and_circular_providers(self):
        self.a["statement"] = "x > -1"
        self.start()
        self.assertIn("must prove", self.cli("ack", "L", "A", "Q", good=False))
        self.a["statement"] = "x > 1"
        self.a["assumptions"] = ["x > 1"]
        write(self.f, self.g)
        self.assertIn("outside", self.cli("ack", "L", "A", "Q", good=False))
        self.a.update(assumptions=["x = 2"], depends_on=["Q"])
        write(self.f, self.g)
        self.assertIn("cyclic", self.cli("ack", "L", "A", "Q", good=False))

    def test_negation(self):
        self.l.pop("extra")
        self.l.update(status="REFUTED", statement="x <= 0", assumptions=["x = 2"])
        self.q.pop("uses")
        self.start()
        self.assertIn("negated", self.cli("ack", "L", "A", "Q", good=False))
        self.q["uses"] = {"L": {"negated": True}}
        write(self.f, self.g)
        self.cli("ack", "L", "A", "Q")
        self.cli("check")
        self.q["statement"] = "x <= 0"
        write(self.f, self.g)
        self.assertIn("repeats", self.cli("ack", "L", "A", "Q", good=False))

    def test_migrated_ordering_prose_edit(self):
        # The archived 3.0 files stay byte-identical. Prepare the new graph in a copy.
        shutil.copytree(ROOT / "validation/v3/ordering", self.p)
        g = read(self.f)
        note = "deliverables/adjacent-labels.md"
        g.update(schema=2, presentation=[note])
        # Spell common premises identically in this fresh project copy.
        for c in g["claims"]:
            c["assumptions"] = ["All permutations allowed, ordinary row."]
            c["evidence"] = list(dict.fromkeys([p for p in c["evidence"] if p != note] + ["inquiry/proof.md"]))
        write(self.f, g)
        self.cli("ack", *[n["id"] for n in g["claims"]])
        self.cli("ack-presentation")
        old = read(self.f)
        f = self.p / note
        f.write_bytes(f.read_bytes()+b"\n")
        self.assertIn("Presentation changed", self.cli("check"))
        self.assertIn("presentation", self.cli("check", "--delivery", good=False))
        self.cli("ack-presentation")
        self.cli("check", "--delivery")
        self.assertEqual(read(self.f)["claims"], old["claims"])
        self.assertIn("PASS", invoke(self.p/"inquiry/verify.py"))
        write(self.p / "inquiry/proof.md", "changed scientific evidence")
        self.assertIn("recheck", self.cli("check", good=False))
        self.cli("ack-presentation", good=False)

    def test_presentation_on_save(self):
        self.g["presentation"] = ["note.md"]
        self.start()
        write(self.p / "note.md", "At x = 2, x > 0.")
        self.cli("ack", "L", "A", "Q")
        self.cli("ack-presentation")
        self.d["delivery"] = "DELIVERED"
        self.save(0)
        write(self.p / "note.md", "At x = 2, x > 0.\n")
        self.assertIn("Presentation changed", self.cli("check"))
        self.assertIn("presentation", self.save(1, good=False))
        self.cli("ack-presentation")
        self.save(1)
        self.journal("verify")
        self.assertNotIn("changed/missing", self.journal("inspect"))
        self.g["presentation"] = ["proof.md"]
        write(self.f, self.g)
        self.assertIn("separate", self.cli("check", good=False))

    def test_review_bound_to_scientific_inputs(self):
        self.start()
        self.cli("ack", "L", "A", "Q")
        basis = self.cli("basis", "Q").strip()
        g = read(self.f)
        q = g["claims"][-1]
        q.update(audit="INDEPENDENT")
        write(self.f, g)
        self.assertIn("review", self.cli("ack", "Q", good=False))
        q.update(review="review.json")
        write(self.f, g)
        receipt = dict(claim="Q", reviewer="fixture", exposure="read definitions then proof",
                       finding="checked transitivity", outcome="ACCEPTED", basis=basis)
        write(self.p / "review.json", receipt)
        self.assertIn("INDEPENDENT", self.cli("check"))
        self.d["audit"] = "INDEPENDENT"
        self.save(0)
        write(self.p / "proof.md", "Revised derivation.")
        self.assertEqual(self.cli("affected", "L").strip(), "L Q")
        self.assertIn("review", self.cli("ack", "L", "A", "Q", good=False))
        self.assertNotEqual(basis, self.cli("basis", "Q").strip())
        self.assertIn("review", self.save(1, good=False))

    def test_no_schema_downgrade(self):
        self.start()
        self.cli("ack", "L", "A", "Q")
        self.save(0)
        self.g.pop("schema")
        self.q.update(depends_on=[])
        self.q.pop("uses")
        write(self.f, self.g)
        self.cli("ack", "L", "A", "Q")
        self.assertIn("downgrade", self.save(1, good=False))


if __name__ == "__main__":
    unittest.main(verbosity=2)
