"""Offline 3.3 integration tests. All examples, receipts and identities are synthetic."""
import json
import unittest
import test_v32 as v

SCOPE = dict(object="fixed sector", measure="weighted mean", quantifier="uniform",
             witness="same component", assumptions="H", limits="size then time", scale="all R")


def note(k, route="A", kind="need", **fields):
    x = dict(kind=kind, id=k, route=route, text="Uniform tail estimate", topic="tail",
             scope=SCOPE, sources=["proof.md"])
    if kind == "offer":
        x.update(basis="derived", effect="Bounds the missing tail")
    return dict(x, **fields)


def pair():
    return [note("a", paused=True), note("b","B"), note("result","C","offer")]


def sign(t, features=None):
    t.write("problem-card.md","original task")
    extra = ["--features", features] if features else []
    p = t.op("route","propose","--tier","campaign" if features else "compact",*extra)
    t.write("approval.json",dict(p,decision="APPROVED",signed_by="Test author"))
    t.op("route","sign","approval.json")


class Notes(v.Temp):
    def setUp(self):
        super().setUp()
        self.j = self.p/".research-journal"
        self.write("proof.md","fixed inputs")
        self.ev = ["problem-card.md","proof.md"]

    def put(self, base, events=None, **fields):
        if events is not None:
            fields["memory_delta"] = events
        fields.setdefault("evidence",self.ev)
        return self.save(base, **fields)

    def record(self, i):
        return v.read(self.j/f"records/{i:09d}.json")["record"]

    def test_legacy_and_unchanged_snapshots(self):
        self.put(0)
        self.assertNotIn("memory_sha256", self.record(1))
        self.assertEqual(self.op("memory")["results"], [])
        self.put(1,pair())
        self.put(2)
        self.assertEqual(self.record(2)["memory_sha256"], self.record(3)["memory_sha256"])
        self.assertFalse((self.p/"inquiry/focus.json").exists())
        self.assertNotIn("memory_changes",self.record(3))

    def test_signed_compact_reactivation(self):
        sign(self)
        self.put(0,[note("a",paused=True),note("b","B"),note("c")])
        shared = self.op("obstacles")["shared"]
        self.assertEqual(shared[0]["routes"],["A","B"])
        self.put(1,[note("result","C","offer",basis="conditional")])
        b = self.op("brief")
        self.assertEqual(b["route"]["tier"],"compact")
        self.assertEqual(b["memory"]["compare"][0]["need"],"a")
        self.assertTrue(b["memory"]["compare"][0]["revisit"])
        self.assertIsNone(b["active_target"])
        self.assertFalse(self.f.exists())
        self.assertEqual((b["research"],b["target_audit"]),("OPEN","PENDING"))
        self.assertEqual(len(self.op("connections")["compare"]),3)

    def test_explicit_scope_copy_does_not_link_versions(self):
        o = note("a1","C","offer",scope_from="a")
        del o["scope"],o["topic"]
        self.put(0,[note("a"),o])
        self.assertTrue(self.op("connections")["compare"])
        self.put(1,[dict(retire="a",reason="archived")])
        self.assertEqual(self.op("memory")["results"][0]["scope"],SCOPE)
        self.put(2,[dict(o,id="new")],good=False)

    def test_all_scope_axes_and_basis(self):
        changes = [note("a"),note("b"),note("c","B",scope=dict(SCOPE,witness="separate"))]
        changes += [note(k,"C","offer",scope=dict(SCOPE,**{k:"other"})) for k in SCOPE]
        changes += [note(k,"C","offer",basis=k) for k in ("empirical","conjecture","refuted")]
        self.put(0,changes)
        self.assertFalse(self.op("obstacles")["shared"])
        c = self.op("connections")
        self.assertFalse(c["compare"])
        self.assertEqual({p["check"][0] for p in c["mismatch"]}, set(SCOPE) | {"basis"})

    def test_unkeyed_unknown_and_review(self):
        x = dict(id="key",kind="offer",route="D",text="A separate observation",premises="finite",
                 sources=["proof.md"],review="note.md",basis="empirical",effect="Sets a scale",main=True)
        self.write("note.md","reviewer note")
        self.ev.append("note.md")
        scope = dict(SCOPE,measure="?")
        self.put(0,[x,note("gap",scope=scope),note("y","E","offer",scope=scope)])
        row = self.op("memory")["results"][0]
        self.assertEqual(row["review_status"],"NOTE_ONLY")
        self.assertFalse(self.op("connections")["compare"])
        self.write("note.md","changed review")
        self.assertTrue(self.op("memory")["hold"])
        self.put(1)
        self.assertEqual(self.op("memory")["recheck"],["key"])

    def test_live_drift_sticky_stale_and_missing(self):
        self.put(0,pair())
        self.write("proof.md","changed inputs")
        self.assertEqual(self.op("brief")["project"],"RECONCILE")
        self.assertFalse(self.op("strategy")["prompts"])
        self.assertEqual(len(self.op("memory")["recheck"]),3)
        self.put(1)
        self.write("proof.md","fixed inputs")
        self.put(2)
        self.assertEqual(len(self.op("memory")["recheck"]),3)
        self.assertFalse(self.op("connections")["compare"])
        self.put(3,[note("new","C","offer",replaces="result")])
        self.put(4,evidence=["problem-card.md"])
        self.assertIn("new",self.op("memory")["recheck"])

    def test_graph_link_never_upgrades_an_offer(self):
        self.graph(v.node("Q"))
        self.s("Q")
        self.put(0,[note("need"),note("opt","B","offer",claim="Q",basis="conditional"),
                    note("missing","C","offer",claim="Z"),note("valid","D","offer",claim="Q")],
                 status="PROVED",audit="SELF_CHECK")
        m = self.op("memory")
        self.assertEqual(m["recheck"],["missing","opt"])
        self.assertEqual(len(m["results"]),1)
        self.assertEqual(m["results"][0]["review_status"],"UNTRACKED")
        self.assertEqual(m["results"][0]["graph_reference"]["audit"],"SELF_CHECK")
        self.assertEqual(len(self.op("connections")["compare"]),1)

    def test_invalid_events_leave_head_intact(self):
        self.put(0,[note("a")])
        for bad in ([note("a")],[note("b",scope={})],[note("b",sources=["missing"])],
                    [{"retire":"a"}],[note("z",audit="INDEPENDENT")],
                    [note("b",paused="yes")],{"bad":1},
                    [dict(kind="progress",need="a",impact="technical",text="test",sources=["proof.md"],
                          threshold=dict(old="1",new="1/0",op=">",bound="1"))],
                    [note("x"+str(i)) for i in range(15)]):
            self.assertIn("memory", self.put(1,bad,good=False))
        self.assertEqual(self.op("brief")["checkpoint"],1)

    def test_dismiss_retire_and_replace(self):
        self.put(0,pair())
        self.put(1,[dict(dismiss=["a","result"],reason="wrong boundary")])
        self.assertEqual(len(self.op("connections")["compare"]),1)
        self.put(2,[dict(retire="b",reason="outside scope"),note("next","C","offer",replaces="result")])
        self.assertTrue(self.op("connections")["compare"][0]["revisit"])
        self.assertFalse(self.op("obstacles")["shared"])
        self.assertEqual(self.record(3)["memory_changes"][0]["reason"],"outside scope")

    def test_threshold_and_three_local(self):
        self.put(0,[note("a")])
        y = dict(kind="progress",need="a",impact="technical",text="Refine power",sources=["proof.md"])
        for i in range(1,4):
            self.put(i,[dict(y,threshold=dict(old="5/3",new="3/2",op="<",bound="1.50"))])
        self.assertEqual(self.op("strategy")["prompts"][0]["trigger"], "three_local")
        self.put(4,[dict(y,threshold=dict(old="3/2",new="4/3",op="<",bound="1.50"))])
        self.assertEqual(self.op("strategy")["prompts"][0]["trigger"], "crossed")
        self.put(5,[dict(y,impact="exclusion")])
        self.assertFalse(self.op("strategy")["prompts"])
        self.assertEqual(self.op("brief")["research"], "OPEN")

    def test_documented_series(self):
        example = v.read(v.SKILL/"assets/memory.example.json")
        for path in example["evidence"][1:]:
            self.write(path, "fixture for " + path)
        notes = example["memory_delta"]
        self.put(0,notes[:2],evidence=example["evidence"][:3])
        self.put(1,notes[2:],evidence=example["evidence"])
        self.assertEqual(len(self.op("obstacles")["shared"]),1)
        self.assertEqual(len(self.op("connections")["compare"]),2)
        self.assertEqual(self.op("strategy")["prompts"][0]["trigger"],"crossed")

    def test_amendment_preserves_history(self):
        self.put(0,pair())
        d = v.read(v.SKILL/"assets/draft.template.json")
        d.update(problem="Revised problem",evidence=self.ev)
        self.write("revision.txt","explicit amendment in fixture")
        v.invoke(v.JOURNAL,"--root",self.p,"save","-","--base","1","--amend-target","revision.txt",inp=json.dumps(d))
        self.assertFalse(self.op("memory")["needs"])
        self.assertIn("memory_sha256",self.record(1))
        self.assertIn("memory_reset",self.record(2))

    def test_snapshot_damage_suspends_resume(self):
        self.put(0)
        self.put(1,pair())
        p = self.j/"objects"/self.record(2)["memory_sha256"]
        p.write_bytes(b"broken")
        self.assertIn("RECOVERY_PENDING",self.op("connections",good=False))
        v.invoke(v.JOURNAL,"--root",self.p,"restore")
        self.assertIn("RECOVERY_PENDING",self.put(1,good=False))

    def test_no_suggestions_on_hold(self):
        self.write("inquiry/focus.json",dict(budget=dict(cap=10,reserve=4,spent=6,unit="min")))
        self.put(0,pair())
        self.assertTrue(self.op("connections")["hold"])
        self.assertFalse(self.op("connections")["compare"])
        self.put(1,delivery="DELIVERED",stop_reason="reserved")
        self.assertFalse(self.op("obstacles")["shared"])

    def test_disabled_focus_and_receipt_pin(self):
        sign(self)
        self.write("inquiry/focus.json",dict(paper="hidden", routes=[{}]))
        self.put(0,pair())
        self.assertIsNone(self.op("brief")["paper"])
        self.write("approval.json","{}")
        self.assertTrue(self.op("connections")["hold"])
        self.put(1,good=False)


class Extension(v.Temp):
    scope = v.Audits.scope
    start = v.Audits.start
    response = v.Audits.response
    submit = v.Audits.submit

    def prepare(self, frozen=False, objection=False):
        sign(self, "journal,packets,focus")
        self.scope()
        self.write("inquiry/focus.json",dict(frozen=frozen,budget=dict(unit="min",cap=24,spent=14,reserve=6)))
        self.save(0)
        self.start()
        self.op("audit","strengthen","critic-1","--request","extra.json",good=False)
        ans = self.response()
        if objection:
            ans["items"][0]["outcome"]="OBJECT"
        receipt = self.submit(ans)["digest"]
        self.order = dict(mode="review_then_strengthen",receipt=receipt,source="proof/L.md",
                          goal="improve_bound",next_reviewer="another fixture",authorization="test mandate",
                          unit="min",remaining=10,reserve=6,limit=4)

    def preview(self, good=False, **fields):
        self.write("extra.json",dict(self.order,**fields))
        return self.op("audit","strengthen","critic-1","--request","extra.json",good=good)

    def test_isolated_read_only_proposal(self):
        self.prepare()
        before = {p:p.read_bytes() for p in self.a.rglob("*") if p.is_file()}
        self.assertEqual(self.preview(True)["state"],"PROPOSAL_ONLY")
        self.assertEqual(before,{p:p.read_bytes() for p in self.a.rglob("*") if p.is_file()})
        self.assertTrue(self.op("audit","coverage")["verified"])
        self.assertEqual(self.op("brief")["research"],"OPEN")

    def test_reject_identity_budget_and_drift(self):
        self.prepare()
        for patch in [dict(next_reviewer=" Fixture-CRITIC-1 "),dict(limit=5),dict(limit=6,remaining=30),
                      dict(unit="hours"),dict(limit=-1),dict(receipt="wrong"),dict(source="different.md")]:
            self.preview(**patch)
        self.write("critic-1.json","changed")
        self.preview()

    def test_reject_freeze(self):
        self.prepare(frozen=True)
        self.preview()

    def test_reject_objection(self):
        self.prepare(objection=True)
        self.preview()

    def test_compact_cannot_strengthen(self):
        sign(self)
        self.assertIn("disables",self.op("audit","strengthen","critic-1","--request","none",good=False))


if __name__ == "__main__":
    unittest.main()
