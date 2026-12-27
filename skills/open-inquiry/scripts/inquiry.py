#!/usr/bin/env python3
"""Open Inquiry Kit 3.3. Local files only. One writer. No remote actions."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import continuity
import journal
import review
import routes


def dispatch(a):
    root = a.root.resolve(strict=True)
    tag = a.round
    if a.cmd=="route":
        if a.mode=="status":
            return routes.route_status(root)
        if a.mode=="propose":
            feats = [x.strip() for x in a.features.split(",") if x.strip()] if a.features else None
            return routes.propose_route(root, a.tier, feats, a.reason)
        with journal.locked(root, True):
            return routes.sign_route(root, a.approval, journal.replace, journal.canonical)
    if a.cmd in ("brief","status"):
        return continuity.brief(root,tag,a.cmd=="status")
    if a.cmd in ("memory","connections","obstacles","strategy"):
        return continuity.brief(root,tag,view=a.cmd)
    if a.cmd=="impact":
        return continuity.impact(root,a.paths)
    if a.cmd=="freeze":
        return review.freeze(root,tag)
    if a.cmd=="audit":
        if a.mode=="strengthen":
            return continuity.strengthen(root,tag,a.slot,a.request)
        if a.mode=="carry":
            return review.carry(root,tag,a.source,a.approval)
        if a.mode=="plan":
            return review.plan(root,tag,a.agents)
        if a.mode=="submit":
            return review.submit(root,tag,a.response)
        if a.mode=="coverage":
            return review.coverage(root,tag,a.inventory)
        return review.reconcile(root,tag,getattr(a,"response",None))
    if a.cmd=="release":
        return review.verify(root,tag,getattr(a,"output",None))


def main():
    for stream in (sys.stdout,sys.stderr):
        if hasattr(stream,"reconfigure"):
            stream.reconfigure(encoding="utf-8")
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root",type=Path,default=Path.cwd())
    cli.add_argument("--round",default="main",help="a fresh name per freeze")
    ops=cli.add_subparsers(required=True,dest="cmd")
    rt=ops.add_parser("route",help="pre-work scale dispatch proposal and user sign-off").add_subparsers(
        required=True,dest="mode")
    rt.add_parser("status",help="inspect current signed dispatch tier and enabled modules")
    prop=rt.add_parser("propose",help="generate an unsigned dispatch proposal for user sign-off")
    prop.add_argument("--tier",choices=("compact","campaign"),required=True,
                      help="compact for short/medium studies; campaign for long-horizon/multi-agent work")
    prop.add_argument("--features",help="comma-separated subset of journal,schema2,focus,schema3,packets")
    prop.add_argument("--reason",help="concise rationale for the proposed scale tier")
    rt.add_parser("sign",help="record a user-signed dispatch approval into inquiry/route.json").add_argument(
        "approval",help="separate project-relative JSON approval signed by the user")
    ops.add_parser("brief",help="recorded state, changes, focus and next decisions")
    ops.add_parser("status",help="separate project, research, audit and handoff states")
    ops.add_parser("memory",help="selected results, gaps, evidence paths and recheck flags")
    ops.add_parser("connections",help="compare offers with route needs, including scope differences")
    ops.add_parser("obstacles",help="group matching needs from distinct routes")
    ops.add_parser("strategy",help="review local progress, threshold tests and possible bridges")
    ops.add_parser("impact",help="potential dependency cone before edits").add_argument("paths",nargs="+")
    ops.add_parser("freeze",help="snapshot the files declared in inquiry/scope.json")
    audit=ops.add_parser("audit").add_subparsers(required=True,dest="mode")
    follow=audit.add_parser("strengthen",help="preview a separate, bounded extension after independent review")
    follow.add_argument("slot",help="accepted critic slot")
    follow.add_argument("--request",required=True,help="project-relative follow-up request JSON")
    carry=audit.add_parser("carry",help="preview or approve a partial carry from a fully returned round")
    carry.add_argument("source",help="previous round name")
    carry.add_argument("--approval",help="fresh JSON decision")
    audit.add_parser("plan").add_argument("--agents",type=int,required=True,help="isolated review slots")
    audit.add_parser("submit").add_argument("response",help="new project-relative response file")
    audit.add_parser("coverage").add_argument("--inventory",action="store_true",
                                             help="check live scope against claim bases before freeze")
    audit.add_parser("objections")
    audit.add_parser("reconcile").add_argument("response",nargs="?",help="new adjudication file or preview")
    release=ops.add_parser("release").add_subparsers(required=True,dest="mode")
    release.add_parser("verify")
    release.add_parser("pack").add_argument("output",help="new project-relative .zip")
    args=cli.parse_args()
    try:
        result=dispatch(args)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        if result.get("verified") is False or result.get("revise"):
            sys.exit(2)
    except (ValueError,OSError,KeyError,IndexError,AttributeError,TypeError,RecursionError,OverflowError) as err:
        cli.exit(1, f"inquiry: HOLD: {err}\n")


if __name__=="__main__":
    main()
