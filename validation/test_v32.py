"""Offline process-level integration and failure tests. All identities and endorsements are fixtures."""
import json
import os
from pathlib import Path
import shutil
import sys
import subprocess
import tempfile
import unittest
import zipfile
from test_v3 import SKILL, ROOT, CLAIMS, JOURNAL, invoke, write, read

S = SKILL/"scripts"
CLI = S/"inquiry.py"


def node(k, deps=(), proofs=None, status="PROVED"):
    return dict(id=k, statement="Claim "+k, assumptions=[], status=status, audit="SELF_CHECK",
                proofs=proofs or [dict(id="one", evidence=[k+".md"], depends_on=list(deps))])


class Temp(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.p=Path(temp.name)/"研究"
        self.p.mkdir()
        self.f=self.p/"inquiry/claims.json"
        self.a=self.p/".research-journal/audits/main"
        self.count=0

    def write(self,path,data):
        write(self.p/path,data)

    def op(self,*args,good=True):
        r=subprocess.run([sys.executable,"-B",str(CLI),"--root",str(self.p),*map(str,args)],capture_output=True,
                         text=True,encoding="utf8",timeout=60)
        self.assertEqual(r.returncode==0,good,(r.stdout,r.stderr))
        return json.loads(r.stdout) if good else r.stdout+r.stderr

    def c(self,*args,good=True):
        return invoke(CLAIMS,"--root",self.p,*args,good=good)

    def s(self,k,label="one",change=None,accept=True):
        extras=["--change",change] if change else []
        doc=json.loads(self.c("propose",k,label,*extras))
        doc.update(reviewer="fixture",exposure="test setup",finding="checked in fixture",outcome="ACCEPTED",
                   same_contract=accept)
        for item in doc.get("checks", {}).values():
            item.update(file=k+".md",quote=(self.p/(k+".md")).read_text(encoding="utf-8").strip(),
                        why="synthetic test of a named obligation")
        self.count+=1
        path=f"r{self.count}.json"
        self.write(path,doc)
        return self.c("sign",k,label,path,good=accept)

    def graph(self,*nodes,**fields):
        g=dict(schema=3,target=nodes[-1]["id"],claims=list(nodes),**fields)
        write(self.f,g)
        for n in nodes:
            self.write(n["id"]+".md","proof of "+n["id"])
        return g

    def save(self,base,good=True,**fields):
        self.write("problem-card.md","original task")
        d=read(SKILL/"assets/draft.template.json")
        d.update(fields)
        return invoke(JOURNAL,"--root",self.p,"save","-","--base",base,inp=json.dumps(d),good=good)


class Paths(Temp):
    def test_local_then_contract(self):
        self.graph(node("A"),node("B",["A"]),node("Q",["B"]))
        for k in "ABQ":
            self.s(k)
        self.c("check")
        old=read(self.f)["claims"][1]["proofs"][0]["seal"]
        self.assertEqual(self.op("impact","A.md")["files"]["A.md"]["downstream_including_direct"],3)
        self.write("A.md","Local proof edit")
        self.assertEqual(json.loads(self.c("paths"))["blocked"],["A","B","Q"])
        self.assertIn("unchanged",self.s("A",accept=False))
        self.s("A",change="local")
        self.assertEqual(read(self.f)["claims"][1]["proofs"][0]["seal"],old)
        self.assertEqual(json.loads(self.c("paths"))["blocked"],["B","Q"])
        self.c("check",good=False)
        self.s("B",change="imports")
        self.assertEqual(json.loads(self.c("paths"))["blocked"],["Q"])
        self.s("Q",change="imports")
        self.c("check")
        graph=read(self.f)
        graph["claims"][0]["exports"]=["uniform error bound changes"]
        write(self.f,graph)
        self.assertIn("interface",self.c("propose","A","one","--change","editorial",good=False))
        self.s("A",change="interface")
        self.assertEqual(json.loads(self.c("paths"))["blocked"],["B","Q"])
        self.s("B",change="imports")
        self.c("check",good=False)
        self.s("Q",change="imports")
        self.c("check")

    def test_reviewed_boundary_cli(self):
        a,b,q=node("A"),node("B",["A"]),node("Q",["B"])
        a["exports"]=["constant independent of n"]
        b["exports"]=["uniform convergence"]
        b["proofs"][0]["consumes"]={"A":a["exports"]}
        q["proofs"][0]["consumes"]={"B":b["exports"]}
        self.graph(a,b,q)
        for k in "ABQ":
            self.s(k)
        old=read(self.f)["claims"][2]["proofs"][0]["seal"]
        self.write("A.md","revised local estimate")
        self.s("A",change="local")
        self.assertEqual(json.loads(self.c("paths"))["blocked"],["B","Q"])
        self.s("B",change="imports")
        self.assertEqual(old,read(self.f)["claims"][2]["proofs"][0]["seal"])
        self.c("check")

    def test_failed_path_fallback_and_no_combining(self):
        q=node("Q",proofs=[dict(id="direct",depends_on=[],evidence=["direct.md"]),
                           dict(id="other",depends_on=[],evidence=["other.md"])])
        self.graph(q)
        for path in ("direct","other"):
            self.write(path+".md","evidence")
            self.s("Q",path)
        self.write("direct.md","changed")
        self.c("check")
        self.assertFalse(json.loads(self.c("paths"))["proofs"]["Q"]["direct"]["valid"])
        (self.p/"other.md").unlink()
        self.c("check",good=False)
        self.s("Q","direct")
        self.c("check")
        self.write("r3.json","re-saved")
        self.c("check",good=False)

    def test_parts_and_common_context(self):
        content="common\n<!-- oik:unit a -->\nfirst\n<!-- oik:end -->\n<!-- oik:unit b -->\nsecond\n<!-- oik:end -->\n"
        def part(k):
            return node(k,proofs=[dict(id="one",depends_on=[],evidence=["shared.md"],parts={"shared.md":[k]})])
        self.graph(part("a"),part("b"))
        self.write("shared.md",content)
        self.s("a")
        self.s("b")
        self.write("shared.md",content.replace("first","First"))
        self.assertEqual(json.loads(self.c("paths"))["blocked"],["a"])
        self.s("a",change="editorial")
        self.c("check")
        self.write("shared.md",content.replace("common","changed"))
        self.assertEqual(json.loads(self.c("paths"))["blocked"],["a","b"])
        self.write("shared.md",content.replace("unit b","unit a"))
        self.c("check",good=False)

    def test_cyclic_or_rhetorical_support(self):
        g=self.graph(node("L",["Q"]),node("Q",["L"]))
        self.assertIn("cyclic",self.c("paths",good=False))
        g["claims"][0]["proofs"][0]["depends_on"]=[]
        g["relations"]=[{"from":"Q","to":"L","kind":"independent_of","reason":"new method"}]
        write(self.f,g)
        self.assertIn("conflicts",self.c("paths",good=False))
        g["relations"][0]["kind"]="removes_assumption"
        g["relations"][0]["premise"]="H"
        write(self.f,g)
        self.c("paths",good=False)
        g["claims"][0]["assumptions"]=["H"]
        write(self.f,g)
        self.s("L")
        self.assertIn("discharge",self.c("propose","Q","one",good=False))

    def test_invalid_path_and_independent_route(self):
        a=node("A")
        a.update(status="OPEN",audit="PENDING",gap="missing",proofs=[])
        q=node("Q",proofs=[dict(id="old",depends_on=["A"],evidence=["Q.md"]),
                           dict(id="fresh",depends_on=[],evidence=["Q.md"])])
        q["audit"]="INDEPENDENT"
        self.graph(a,q)
        self.c("propose","Q","old",good=False)
        self.c("ack","Q",good=False)
        self.s("Q","fresh")
        self.save(0,status="PROVED",audit="INDEPENDENT")
        self.assertEqual(self.op("status")["research"],"PROVED")
        self.write("r1.json","corrupt")
        self.c("check",good=False)

    def test_schema3_journal_and_no_downgrade(self):
        self.graph(node("Q"),presentation=["note.md"])
        self.write("note.md","draft")
        self.s("Q")
        self.c("ack-presentation")
        self.save(0,status="PROVED",audit="SELF_CHECK")
        self.write("note.md","new prose")
        self.c("check","--delivery",good=False)
        self.c("ack-presentation")
        self.c("check","--delivery")
        write(self.f,dict(schema=2,target="Q",claims=[dict(id="Q",statement="Claim Q",assumptions=[],
              status="PROVED",audit="SELF_CHECK",depends_on=[],evidence=["Q.md"])]))
        self.c("ack","Q")
        self.assertIn("downgrade",self.save(1,good=False,status="PROVED",audit="SELF_CHECK"))

    def test_convert_preview_preserves_original(self):
        self.write("inquiry/claims.json",read(ROOT/"examples/conditional-claim.json"))
        original=self.f.read_bytes()
        g=json.loads(self.c("convert"))
        self.assertEqual(self.f.read_bytes(),original)
        self.assertEqual(g["schema"],3)
        write(self.f,g)
        self.write("inquiry/proof.md","proof")
        self.write("deliverables/note.md","text")
        for k in "LAQ":
            self.s(k,"primary")
        self.c("ack-presentation")
        self.c("check","--delivery")


class Audits(Temp):
    def scope(self,roles=None):
        self.write("proof/L.md","sensitive method and conclusion")
        self.write("paper.md","article")
        data=dict(groups=dict(proof=["proof/*.md"],manuscript=["paper.md"]),
                  deliver=["paper.md"])
        if roles:
            data["roles"]={"proof":roles}
            if "rebuild" in roles:
                self.write("prompt.txt","clean question")
                data["blind_inputs"]={"proof/L.md":"prompt.txt"}
        self.write("inquiry/scope.json",data)
        return data

    def start(self,k=1):
        self.op("freeze")
        return self.op("audit","plan","--agents",k)

    def response(self,slot="critic-1"):
        ans=read(self.a/"packets"/slot/"response.json")
        ans.update(reviewer="fixture-"+slot,exposure="only packet")
        for it in ans["items"]:
            it.update(outcome="REBUILT" if ans["role"]=="rebuild" else "ACCEPTED",
                      finding="fixture checked",evidence="fixture calculation")
        return ans

    def submit(self,ans):
        rel=ans["slot"]+".json"
        self.write(rel,ans)
        return self.op("audit","submit",rel)

    def test_coverage_and_pack(self):
        self.scope()
        self.start()
        self.assertIn("missing",self.op("audit","coverage",good=False))
        self.op("release","verify",good=False)
        ans=self.response()
        self.write("incomplete.json",{**ans,"items":ans["items"][:1]})
        self.assertIn("incomplete",self.op("audit","submit","incomplete.json",good=False))
        self.submit(ans)
        self.assertTrue(self.op("audit","coverage")["verified"])
        self.op("release","pack","bundle.zip")
        with zipfile.ZipFile(self.p/"bundle.zip") as z:
            self.assertEqual(z.namelist(),["paper.md"])
        self.op("release","pack","bundle.zip",good=False)
        self.write("critic-1.json",json.dumps(ans)+"\n\n")
        self.assertIn("receipt changed",self.op("release","verify",good=False))

    def test_blind_packet_and_adjudication(self):
        self.scope(["builder","critic","rebuild"])
        self.start(3)
        blind=self.a/"packets/rebuild-1"
        merged=b"".join(p.read_bytes() for p in blind.rglob("*") if p.is_file())
        self.assertIn(b"clean question",merged)
        self.assertNotIn(b"sensitive method",merged)
        self.assertNotIn(b"L.md",merged)
        for role in ("builder","rebuild","critic"):
            ans=self.response(role+"-1")
            if role=="critic":
                ans["items"][0]["outcome"]="OBJECT"
            self.submit(ans)
        issues=self.op("audit","objections")
        self.assertEqual(len(issues["issues"]),2)
        self.op("release","verify",good=False)
        reply=issues["template"]
        reply.update(adjudicator="lead")
        for d in reply["decisions"]:
            d.update(decision="CONFIRMED",reason="fixture comparison")
        self.write("decision.json",reply)
        self.op("audit","reconcile","decision.json")
        self.op("release","verify")
        self.write("decision.json","change")
        self.op("release","verify",good=False)

    def test_recompute_and_file_drift(self):
        self.write("numbers/C.md","quantity")
        data=dict(groups={"constant":["numbers/*.md"]})
        self.write("inquiry/scope.json",data)
        self.assertIn("recompute",self.op("freeze",good=False))
        data["roles"]={"constant":["recompute"]}
        self.write("inquiry/scope.json",data)
        self.start()
        ans=self.response("recompute-1")
        ans["items"][0]["evidence"]=""
        self.write("test.json",ans)
        self.op("audit","submit","test.json",good=False)
        self.submit(self.response("recompute-1"))
        self.op("release","verify")
        self.write("numbers/D.md","new unit")
        self.op("release","verify",good=False)
        (self.p/"numbers/D.md").unlink()
        self.write("numbers/C.md","revision")
        self.op("release","verify",good=False)
        self.op("freeze",good=False)

    def test_carry_pins_prior_receipts(self):
        self.scope()
        self.start()
        self.submit(self.response())
        self.write("paper.md","changed article")
        nxt=("--round","second")
        self.op(*nxt,"freeze")
        form=self.op(*nxt,"audit","carry","main")
        self.assertEqual(form["include"],["proof/L.md"])
        form.update(unchanged_dependencies=True,reviewer="lead",reason="unaffected proof")
        self.write("carry.json",{**form,"include":["paper.md"]})
        self.op(*nxt,"audit","carry","main","--approval","carry.json",good=False)
        self.write("carry.json",form)
        self.op(*nxt,"audit","carry","main","--approval","carry.json")
        self.op(*nxt,"audit","plan","--agents",1)
        self.a=self.a.parent/"second"
        resp=self.response()
        self.assertEqual(len(resp["items"]),1)
        self.write("second.json",resp)
        self.op(*nxt,"audit","submit","second.json")
        self.assertEqual(self.op(*nxt,"audit","coverage")["carried_units"],1)
        self.op(*nxt,"release","verify")
        self.write("critic-1.json","overwritten original review")
        self.op(*nxt,"release","verify",good=False)

    def test_packet_mutation(self):
        self.scope()
        self.start()
        packet=self.a/"packets/critic-1/inputs/proof/L.md"
        write(packet,"a different proof")
        self.assertIn("modified review packet",self.op("audit","coverage",good=False))

    def test_unresolved_objections_and_identity(self):
        self.scope(["builder","critic"])
        self.start(2)
        ans=self.response()
        ans["items"][0]["outcome"]="OBJECT"
        self.submit(ans)
        b=self.response("builder-1")
        b["reviewer"]=ans["reviewer"]
        self.write("wrong.json",b)
        self.op("audit","submit","wrong.json",good=False)
        self.submit(self.response("builder-1"))
        d=self.op("audit","objections")["template"]
        d["adjudicator"]=ans["reviewer"]
        d["decisions"][0].update(decision="CONFIRMED", reason="self")
        self.write("self.json",d)
        self.op("audit","reconcile","self.json",good=False)
        d["adjudicator"]="lead"
        d["decisions"][0]["decision"]="REVISE"
        self.write("lead.json",d)
        self.op("audit","reconcile","lead.json",good=False)
        self.op("release","verify",good=False)

    def test_open_research_with_verified_delivery(self):
        self.scope()
        self.write("inquiry/focus.json",dict(open_questions=["which limit?"]))
        self.save(0,delivery="DELIVERED",stop_reason="budgeted examination concluded")
        self.start()
        self.submit(self.response())
        a=self.op("status")
        self.assertEqual([a[k] for k in ("project","research","final_review","delivery","open_problems")],
                         ["COMPLETED","OPEN","COMPLETED","VERIFIED",1])
        self.write("UPDATE.md","new request after the last checkpoint")
        b=self.op("status")
        self.assertEqual((b["project"],b["delivery"]),("RECONCILE","DELIVERED"))

    def test_graph_evidence_outside_scope(self):
        self.scope()
        self.graph(node("Q"))
        self.s("Q")
        self.assertEqual(self.op("audit","coverage","--inventory")["outside_review"],["Q.md"])
        self.start()
        self.submit(self.response())
        report=json.loads(self.op("audit","coverage",good=False))
        self.assertEqual(report["reviewed_units"],2)
        self.assertFalse(report["verified"])
        self.assertIn("outside final review",self.op("release","verify",good=False))

    def test_174_sources(self):
        for i in range(174):
            self.write(f"proof/{i:03}.md","x")
        self.write("inquiry/scope.json",dict(groups=dict(proof=["proof/*.md"])))
        self.write("inquiry/claims.json",dict(schema=2,target="Q",claims=[dict(id="Q",statement="open",
           gap="missing",audit="PENDING",assumptions=[],status="OPEN",depends_on=[],
           evidence=[f"proof/{i:03}.md" for i in range(168)])]))
        inv=self.op("audit","coverage","--inventory")["groups"]["proof"]
        self.assertEqual((len(inv["unmapped"]),len(inv["linked_without_independent_basis"])),(6,168))
        self.assertEqual(sorted(self.start(3)["assignments"].values()),[58,58,58])


class Resume(Temp):
    def test_focus_and_hold(self):
        self.write("inquiry/focus.json",dict(paper="a paper", budget=dict(unit="min",cap=12,spent=3,reserve=3),
             routes=[dict(action="b",cost=8,if_yes="fact",if_no="bound"),
                     dict(action="a",cost=2,if_yes="lemma",if_no="counterexample")]))
        self.save(0)
        brief=self.op("brief")
        self.assertEqual(brief["available"]["research"],6)
        self.assertEqual([r["fit"] for r in brief["routes"]],["FITS","HOLD"])
        self.save(1)
        (self.p/".research-journal/records/000000002.json").unlink()
        out=self.op("brief",good=False)
        self.assertIn("RECOVERY_PENDING_CONFIRMATION",out)
        self.assertNotIn("a paper",out)

    def test_null_is_a_name(self):
        self.write("inquiry/claims.json",dict(schema=2,target="null",active_target="null",claims=[
             dict(id="null",status="OPEN",audit="PENDING",gap="missing",statement="test",
                  assumptions=[],depends_on=[],evidence=[])]))
        for i in range(3):
            self.save(i,next=str(i))
        summary=self.op("brief")
        self.assertEqual(summary["active_target"],"null")
        self.assertEqual(summary["consecutive_saves"],3)
        self.assertTrue(summary["warnings"])
        self.write("UPDATE.md","new author directions")
        self.assertEqual(self.op("brief")["project"],"RECONCILE")

    def test_route_dispatch_and_user_signoff(self):
        self.write("problem-card.md","original task")
        st0=self.op("route","status")
        self.assertFalse(st0["routed"])
        self.assertIn("forbids",self.op("route","propose","--tier","compact","--features","journal,schema3",good=False))
        prop=self.op("route","propose","--tier","compact")
        self.assertEqual(prop["decision"],"PENDING")
        # Pending or agent-forged approvals must fail closed
        self.write("inquiry/route-approval.json",prop)
        self.assertIn("PENDING",self.op("route","sign","inquiry/route-approval.json",good=False))
        forged={**prop,"decision":"APPROVED","signed_by":"assistant"}
        self.write("inquiry/route-approval.json",forged)
        self.assertIn("user/author",self.op("route","sign","inquiry/route-approval.json",good=False))
        # Genuine user sign-off locks compact route
        approved={**prop,"decision":"APPROVED","signed_by":"Hongyi Liu"}
        self.write("inquiry/route-approval.json",approved)
        signed=self.op("route","sign","inquiry/route-approval.json")
        self.assertEqual((signed["tier"],signed["signed_by"]),("compact","Hongyi Liu"))
        self.assertEqual(self.op("route","status")["status"],"SIGNED")
        # Schema 2 works cleanly under compact, while Schema 3 and packet review are blocked
        self.write("L.md","proof")
        self.write("inquiry/claims.json",dict(schema=2,target="L",claims=[
            dict(id="L",statement="Claim L",assumptions=[],status="PROVED",audit="SELF_CHECK",
                 depends_on=[],evidence=["L.md"])]))
        self.c("ack","L")
        self.c("check")
        self.assertIn("disables 'schema3'",self.c("convert",good=False))
        self.write("paper.md","draft")
        self.write("inquiry/scope.json",dict(groups=dict(manuscript=["paper.md"]),deliver=["paper.md"]))
        self.assertIn("disables 'packets'",self.op("freeze",good=False))
        self.save(0,status="PROVED",audit="SELF_CHECK",
                  evidence=["problem-card.md","inquiry/route.json","inquiry/route-approval.json"])
        brief=self.op("brief")
        self.assertEqual(brief["route"]["tier"],"compact")
        self.assertTrue(any("scope.json" in w for w in brief["warnings"]))
        # Mutating problem-card.md invalidates the pinned route until re-confirmed
        self.write("problem-card.md","Silently changed problem")
        self.assertIn("problem-card.md changed",self.op("route","status",good=False))
        # User upgrades route to campaign in a fresh approval receipt
        up=self.op("route","propose","--tier","campaign","--features","journal,schema2,schema3,packets")
        up.update(decision="APPROVED",signed_by="Hongyi Liu")
        self.write("inquiry/route-campaign.json",up)
        self.op("route","sign","inquiry/route-campaign.json")
        self.assertEqual(json.loads(self.c("convert"))["schema"],3)
        self.op("freeze")


if __name__=="__main__":
    unittest.main(verbosity=2)
