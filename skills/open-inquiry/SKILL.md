---
name: open-inquiry
description: Conduct rigorous autonomous research on open problems in theoretical physics, mathematics, theoretical computer science, and small-scale quantitative theory across sessions. Use when scoping a broad research direction into a problem card, running discriminating derivations or calculations, auditing candidate proofs/counterexamples, resuming a checkpointed inquiry, or delivering a reproducible report or manuscript.
---

# Open Inquiry

A structured research workflow for **open problems in theoretical physics, mathematics, theoretical computer science (TCS), and small-scale quantitative theory**—where claims have explicit definitions, quantifiers, limits, and verifiable analytical proofs, exact certificates, counterexamples, or discriminating finite computations.

## Core Principles

1. **Authorization first**: Read `problem-card.md` (or current user instructions) and local project rules before spending compute or starting work. On resumption, recover `.research-journal/` before choosing any action. If recovery enters `RECOVERY_PENDING_CONFIRMATION`, never treat archived pre-damage authorization, budget, or next steps as active until re-confirmed.
2. **Discriminating decisions & bounded free exploration**:
   - **At major research branch decisions and significant resource commitments** (compute runs, long proof commitments, choosing between competing mechanisms), name at least two live competing explanations or outcomes, pick the cheapest derivation, construction, calculation, or primary-source check that treats them differently, and record what each outcome will change *before* running it.
   - **Bounded free derivation & structural exploration**: Within an explicit small time, step, or compute budget cap recorded upfront, you MAY perform open-ended analytical derivation, reformulation, or exploration of a new mathematical structure/ansatz to generate candidate mechanisms—transitioning to a discriminating test once a concrete candidate emerges.
   - A sharper estimate counts as progress **only** when it crosses an identified threshold, produces an explicit witness, or removes a specific dependency. If a planned expensive test would not change the next decision under either outcome, choose a different test.
   - Do not add ceremony or spawn independent reviewers for routine arithmetic or trivial steps.
3. **Separate process completion from scientific status**: Delivering a verified partial result or sharpest remaining obstruction (`OPEN`) within budget is a valid completed delivery. Never stretch a restricted result to cover the original unrestricted claim.
4. **Preserve history**: Keep original and restricted claims separately labeled. When evidence reverses an earlier result, retain the earlier derivation, counterevidence, and impacted dependencies rather than erasing them.

## Controlled Claim Status Vocabulary

Use these exact labels in checkpoints, derivations, and final reports:

| Status | Meaning |
|---|---|
| `PROVED` | Complete deductive argument covering the authorized object class with every hypothesis checked. |
| `REFUTED` | Explicit admissible counterexample violating the stated claim (class membership audited first). |
| `CONDITIONAL` | **Closed, complete proof** under explicitly stated additional hypotheses beyond the original statement (i.e., `Original + Extra Hypotheses => Conclusion` is itself proved without gaps). |
| `EMPIRICAL_SUPPORT` | Finite numerical/symbolic evidence consistent with a claim, without a bridge to the target class. |
| `OPEN` | Neither proved nor refuted—**any unclosed or incomplete proof MUST remain `OPEN`**, never `CONDITIONAL`; state the sharpest remaining obstruction and next discriminating step. |
| `SUPERSEDED` | Earlier claim or route replaced after new evidence; kept in the ledger for traceability. |

## Entry Modes

Determine which mode applies on turn 1:

- **Mode 0 — Scope a broad direction** (no concrete `problem-card.md` yet): Load [scoping](references/scoping.md).
- **Mode 1 — Start a new inquiry** (`problem-card.md` exists, no `.research-journal/` yet):
  1. Record the question in the author's terms alongside a formal testable version (admissible object class, conventions, quantifiers, order of limits, answer criterion, hard conditions, and budget including audit/delivery reserve).
  2. State explicitly what remains the author's decision.
  3. Create the initial plan and save checkpoint 1 via [state](references/state.md) before launching major work.
- **Mode 2 — Resume an existing inquiry** (`.research-journal/` exists or resumption requested): Load [state](references/state.md) and complete recovery **before** proposing work or spending resources.

## On-Demand Module Routing

Load only the reference file(s) needed for the current step:

| Current situation or next step | Load module | Required output before moving on |
|---|---|---|
| Only a broad direction or paper lead; need candidate questions and a problem card | [scoping](references/scoping.md) | 2–4 scoped candidates + draft `problem-card.md` for sign-off |
| Formalizing a statement, auditing quantifiers/limits, verifying a literature theorem, exploring new structure, or breaking degeneracy between competing explanations | [theory](references/theory.md) | Quantified statement, primary locator, assumption-mapping table, or discriminating probe |
| Designing or running a discriminating calculation, symbolic/exact certificate, or finite counterexample check | [tests](references/tests.md) | Pre-registered plan, raw inputs/outputs, exact witness/certificate, and explicit finite-to-target bridge |
| Verifying a load-bearing proof, counterexample, or main conclusion before acceptance or delivery | [audit](references/audit.md) | Frozen candidate + dependency list, independent reconstruction/adversarial critique, resolution log |
| Starting, resuming, finishing a milestone, starting an expensive/long job, handling damaged-checkpoint recovery, or updating authorization/budget | [state](references/state.md) | Verified checkpoint in `.research-journal/STATE.md` + divergence check |
| Main claim settled, marginal tests repeat prior evidence, or budget reaches delivery reserve | [delivery](references/delivery.md) | Scoped standalone deliverable, reproducible sources, cold-read review, archived ledger |
| Author explicitly requests a Letter laid out in *Physical Review Letters* format (formatting only; no submission or peer review implied) | [Letter profile](profiles/Letter.md) | 4-page REVTeX Letter + standalone Supplement + cold read + APS length check |

## Recommended Project Layout

Keep all evidence and state inside the research project:

- `problem-card.md` — authorized question, hard conditions, budget, and delivery contract (template: `assets/problem-card.template.md`).
- `inquiry/` — working plans, derivations, scripts, raw outputs, and audit records.
- `deliverables/` (or project root if requested) — final report/manuscript, figures, editable sources, and reproduction instructions.
- `.research-journal/` — immutable checkpoint store managed exclusively by `scripts/journal.py`.

## Autonomy, Parallelism, and Escalation

- **Work autonomously** through ordinary technical obstacles, bounded exploratory derivations, proof repairs, and routine authorized calculations without asking the author to approve every step.
- **Parallelize safely**: Run independent tasks in parallel (e.g., literature check, cold audit, independent numerical verification) only after shared inputs/definitions are frozen and within the actual resource budget. Resolve prerequisites before downstream steps assume them.
- **STOP and ask the author** before:
  - Resolving genuine ambiguity in research purpose or relaxing any hard condition / answer criterion;
  - Exceeding the authorized compute/time/usage budget or spending the delivery reserve;
  - Confirming active authorization, remaining budget, and next steps after `RECOVERY_PENDING_CONFIRMATION` if live authorization or budget cannot be verified directly from disk/author records;
  - Replacing a user-modified working file with archived bytes from `.research-journal/`;
  - Taking irreversible actions, publishing externally, or sending private text/code to external services.
