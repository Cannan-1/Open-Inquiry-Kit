---
name: open-inquiry
description: Investigate open questions, construct or challenge a theory, prove or refute a claim, resume long research, organize independent review, select a paper's main argument, test novelty or edit a manuscript. Respect status-only, review-only and writing-only requests.
---

# Open Inquiry

Keep the author's question and hard constraints fixed. Match their language. Choose methods freely within scope and load only the instructions needed for the current step.

## Scope & Pre-Work Dispatch

- **Review, edit or positioning.** Use [audit](references/audit.md), [writing](references/writing.md) or [positioning](profiles/Positioning.md). Standalone requests need no journal or route.
- **Explore options.** Use [scoping](references/scoping.md) or [discovery](references/discovery.md). Stop at recommendations when asked for options.
- **Status or resume.** Run `python .agents/skills/open-inquiry/scripts/inquiry.py route status` and `inquiry.py brief`. Check [state](references/state.md), changes, jobs, authority, spend and reserve. Status alone permits inspection only.
- **Start research.** Record target, quantifiers, constraints, success criteria, authority, budget and delivery in the [problem card](assets/problem-card.template.md). If `inquiry/route.json` is unsigned, **pause before substantial work and ask the user** to choose and sign [dispatch](references/dispatch.md) tier `compact` (中小课题轻量模式: card + journal + optional [schema 2](references/claims.md); heavy modules off) or `campaign` (长时间攻坚分包模式: user-selected `focus.json`, [schema 3](references/routes.md) or [review packets](references/review.md)). Never self-sign `signed_by`.

## Investigate

1. State what settles each direction. Check [hypotheses and limits](references/theory.md) and checkpoint initial authority.
2. Before costly forks compare predictions, costs and consequences. Separate [exploration and confirmation](references/tests.md). Use [continuity](references/continuity.md) across sessions. Preserve failures.
3. At a stall or before leaving a gap, use [persistence](references/persistence.md). Trace a hard lemma back from downstream uses and test structural alternatives against the original target.
4. Audit decisive steps and checkpoint results. Check [deepening](references/deepening.md) and [paper focus](references/mainline.md) before extensions, [novelty](references/novelty.md) before priority claims.
5. Stop exploration at a freeze, explicit stop or reserve. For authorized team audits use [review packets](references/review.md). [Deliver](references/delivery.md) via [A](references/pdf.md) (discussion PDF), [B](profiles/Letter.md) (journal LaTeX) or [C](profiles/Positioning.md) (literature dossier).

## Verdict

`PROVED` establishes P with its premises. `REFUTED` establishes its negation (one legal counterexample defeats universality; refuting existence excludes every witness). `CONDITIONAL` closes a separate result under a named extra assumption. `EMPIRICAL_SUPPORT` records a scoped observation with uncertainty. `OPEN` locates the remaining gap. `SUPERSEDED` names a replacement. Reopen unsupported claims unless a complete proof path survives.

Separate research, review, completion and delivery. Keep internal labels out of prose. Respect privacy, authority and reserves; never publish, share, spend or act irreversibly beyond permission. Authorized parallel work shares frozen inputs and one budget, with disjoint outputs and one journal writer.
