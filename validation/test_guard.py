
"""Tiny offline examples, separate from user data. Receipts are synthetic fixtures only."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "skills" / "open-inquiry" / "scripts"))
import claims

E = "bound C independent of d"
G = "residual O(d^-2) uniformly"


class GuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=HERE)
        self.root = Path(self.tmp.name).resolve()
        self.assertEqual(self.root.parent, HERE)
        self.addCleanup(self.tmp.cleanup)
        (self.root / "inquiry").mkdir()
        self.path = self.root / claims.GRAPH
        self.n = 0

    def put(self, name, value):
        path = self.root / name
        path.write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")
        return path

    def graph(self, named=False, last=True):
        nodes = []
        for j, k in enumerate("PQR"):
            p = dict(id="one", depends_on=list("PQR"[max(j-1, 0):j]), evidence=[k+".md"])
            n = dict(id=k, statement="test "+k, assumptions=[], status="PROVED",
                     audit="SELF_CHECK", proofs=[p])
            if named:
                if j < 2:
                    n["exports"] = [[E], [G]][j]
                if j == 1 or (j == 2 and last):
                    p["consumes"] = [{"P":[E]}, {"Q":[G]}][j-1]
            self.put(k+".md", k+" line, n^-2 and uniform C, beta then d")
            nodes.append(n)
        self.put(claims.GRAPH, dict(schema=3, target="R", claims=nodes))

    def edit(self, fn):
        g = json.loads(self.path.read_text(encoding="utf-8"))
        fn(g["claims"])
        self.put(claims.GRAPH, g)

    def state(self):
        return claims.route_analysis(self.root)

    def blocked(self):
        return self.state()[0][3]

    def approve(self, key, edit=None, change=None, route="one"):
        import routes
        analysis = self.state()
        row = analysis[1][key][route]
        r = routes.proposal(key, route, row, "SELF_CHECK", change)
        r.update(reviewer="synthetic", exposure="fixture", outcome="ACCEPTED",
                 finding="test only", same_contract=True)
        for item in r.get("checks", {}).values():
            item.update(file=key+".md", quote=key+" line", why="synthetic check")
        if edit:
            edit(r)
        self.n += 1
        ref = "inquiry/test-%d.json" % self.n
        self.put(ref, r)
        with contextlib.redirect_stdout(io.StringIO()):
            routes.sign(SimpleNamespace(**vars(claims)), self.root, analysis, key, route, ref)
        return r

    def initial(self, **kw):
        self.graph(**kw)
        for k in "PQR":
            self.approve(k)
        self.assertFalse(self.blocked())

    def test_00_schema2_is_lazy(self):
        self.assertNotIn("routes", sys.modules)
        self.graph()
        def simple(ns):
            for node in ns:
                p = node.pop("proofs")[0]
                node.update(depends_on=p["depends_on"], evidence=p["evidence"])
        g = json.loads(self.path.read_text(encoding="utf-8"))
        simple(g["claims"])
        g["schema"] = 2
        self.put(claims.GRAPH, g)
        with contextlib.redirect_stdout(io.StringIO()):
            claims.acknowledge(self.root, list("PQR"))
        claims.snapshot(self.root)
        self.assertFalse(set(sys.modules) & {"routes","review","continuity"})
        self.assertEqual(list((self.root/"inquiry").iterdir()), [self.path])
        self.put("P.md", "changed")
        self.assertEqual(claims.analyze(self.root)[3], set("PQR"))

    def test_default_propagates_past_same_contract(self):
        for edit in ("C depends on d", "n^-1", "d then beta"):
            self.initial()
            self.put("P.md", edit)
            self.assertEqual(self.blocked(), set("PQR"))
            self.approve("P", change="local")
            self.assertEqual(self.blocked(), set("QR"))
            self.approve("Q", change="imports")
            self.assertEqual(self.blocked(), {"R"})
            self.approve("R", change="imports")
            self.assertFalse(self.blocked())

    def test_editorial_does_not_bypass(self):
        self.initial(named=True)
        self.put("P.md", "P line, edited punctuation.")
        self.approve("P", change="editorial")
        self.assertEqual(self.blocked(), set("QR"))

    def test_named_stops_only_after_consumer_review(self):
        self.initial(named=True)
        old = self.state()[1]["R"]["one"]["source"]["seal"]
        self.put("P.md", "P line additional proof detail")
        self.approve("P", change="local")
        self.assertEqual(self.blocked(), set("QR"))
        with self.assertRaises(ValueError):
            self.approve("Q", lambda r: r.pop("checks"))
        self.assertEqual(self.blocked(), set("QR"))
        self.approve("Q", change="imports")
        self.assertFalse(self.blocked())
        self.assertEqual(old, self.state()[1]["R"]["one"]["source"]["seal"])

    def test_unnamed_consumer_stays_conservative(self):
        self.initial(named=True, last=False)
        self.put("P.md", "P line local")
        self.approve("P")
        self.approve("Q")
        self.assertEqual(self.blocked(), {"R"})

    def test_consumer_own_bytes_reach_next_user(self):
        self.initial(named=True)
        self.put("Q.md", "Q line changed power")
        self.approve("Q", change="local")
        self.assertEqual(self.blocked(), {"R"})

    def test_changed_revision_crosses_boundary(self):
        self.initial(named=True)
        self.edit(lambda ns: ns[0].update(revision=1))
        self.approve("P", change="interface")
        self.approve("Q", change="imports")
        self.assertEqual(self.blocked(), {"R"})

    def test_removed_or_unknown_export(self):
        self.initial(named=True)
        self.edit(lambda ns: ns[0].update(exports=["weaker"]))
        self.approve("P")
        self.assertEqual(self.blocked(), set("QR"))
        with self.assertRaises(ValueError):
            self.approve("Q")

    def test_boolean_or_wrong_excerpt_is_insufficient(self):
        self.graph(named=True)
        with self.assertRaises(ValueError):
            self.approve("P", lambda r: r.pop("checks"))
        with self.assertRaises(ValueError):
            self.approve("P", lambda r: r["checks"]["P:"+E].update(quote="not in P"))
        with self.assertRaises(ValueError):
            self.approve("P", lambda r: r["checks"]["P:"+E].update(why=" "))
        self.assertEqual(self.blocked(), set("PQR"))

    def test_quote_cannot_come_from_sibling_unit(self):
        self.graph(named=True)
        self.put("P.md", "<!-- oik:unit u -->\nP line\n<!-- oik:end -->\n"
                        "<!-- oik:unit v -->\nother quote\n<!-- oik:end -->\n")
        self.edit(lambda ns: ns[0]["proofs"][0].update(parts={"P.md":["u"]}))
        with self.assertRaises(ValueError):
            self.approve("P", lambda r: r["checks"]["P:"+E].update(quote="other quote"))
        self.approve("P")

    def test_direct_edge_cannot_hide_behind_checked_chain(self):
        self.graph(named=True)
        self.edit(lambda ns: ns[2]["proofs"][0].update(
            depends_on=["P","Q"], consumes={"P":[E],"Q":[G]}))
        for k in "PQR":
            self.approve(k)
        self.put("P.md", "P line with different uniformity")
        self.approve("P")
        self.approve("Q")
        self.assertEqual(self.blocked(), {"R"})
        self.assertEqual(self.state()[1]["R"]["one"]["local_boundary"], ["Q"])

    def test_unnamed_second_parent_disables_boundary(self):
        self.graph(named=True)
        def add_parent(ns):
            ns[1]["proofs"][0]["depends_on"].append("T")
            ns.append(dict(id="T", statement="supplement", assumptions=[], status="PROVED",
                           audit="SELF_CHECK", proofs=[dict(id="one", depends_on=[], evidence=["T.md"])]))
        self.edit(add_parent)
        self.put("T.md", "T line")
        for k in "PTQR":
            self.approve(k)
        self.put("P.md", "P line proof change")
        self.approve("P")
        self.approve("Q")
        self.assertEqual(self.blocked(), {"R"})

    def test_legacy_import_does_not_silently_pass(self):
        self.initial()
        row = self.state()[1]["Q"]["one"]
        old = claims.fingerprint({"P":self.state()[1]["P"]["one"]["contract"]})
        self.assertNotEqual(row["imports"], old)
        self.edit(lambda ns: ns[1]["proofs"][0]["seal"].update(imports=old))
        self.assertEqual(self.blocked(), set("QR"))

    def test_valid_alternative_is_still_available(self):
        self.graph()
        self.put("other.md", "an unrelated proof")
        self.edit(lambda ns: ns[0]["proofs"].append(
            dict(id="other", evidence=["other.md"], depends_on=[])))
        self.approve("P")
        self.approve("P", route="other")
        self.approve("Q")
        self.approve("R")
        self.put("P.md", "changed argument")
        self.assertNotIn("P", self.blocked())
        self.assertTrue(self.state()[1]["P"]["other"]["valid"])
        self.assertIn("Q", self.blocked())


if __name__ == "__main__":
    unittest.main(verbosity=2)
