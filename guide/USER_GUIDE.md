# Open Inquiry User Guide

*Open Inquiry Kit 3.0　　Inquiry, persistence, writing and publishing*

> Pages 1–2 follow a question from problem framing through obstruction and deepening. Page 3 lays out modular scientific writing and publishing. Page 4 covers installation and recovery.

A machine was active for six hours out of twelve. From that summary alone, can an engineer tell how often it switched state? The question is compact enough to solve completely, yet rich enough to show which boundaries belong to the author and how the research agent advances an open problem.

## 1　Frame the question before choosing a method

Start the problem card in your own words, then add the intended reader, non-negotiable conditions, budget, and deliverable genre. Showing that active time cannot determine the switch count requires only two distinct records. Finding a worst-case bound requires both an upper bound and an attaining example, while a full characterization must also establish that no intermediate value is missed.

**Conventions govern the answer.** Divide the window into twelve one-hour intervals, hold the state constant inside each interval, count changes only between neighboring intervals, and keep the last interval separate from the first. Pinning down definitions, quantifiers, and limit order matters far more than prescribing a solution method up front.

**Starting prompt.** Use `$open-inquiry` to investigate the question in `problem-card.md`. Keep the original target and hard constraints fixed, and choose methods freely. At an obstruction, locate the first missing implication and carry a promising alternative through a decisive step. Reserve budget for verification and delivery.

## 2　Turn the first counterexample into reusable structure

Placing all six active hours first gives one switch; alternating active and inactive hours gives eleven. Both records share the same utilization summary. When the goal is to characterize every attainable value, the sharp next question is whether exactly eight switches can occur.

Call a maximal block of identical states a run. Eight switches require nine alternating runs: five active and four inactive. Assign one hour to each run and attach the remaining hours of each state to its first run. The same construction realizes any target count $k$ from one to eleven, since $k+1$ alternating runs require at most six runs per state. The attainable set is therefore

$$
\{1,2,\ldots,11\}.
\tag{1}
$$

The reusable insight was recasting an ordering of twelve hours as an allocation of runs. On harder problems, strip away domain nouns to expose the objects, allowed moves, invariants, and target relation, then search for transferable tools by that abstract structure and verify every imported hypothesis against the local problem.

<!-- page -->

## 3　Pivot substantively when a route stalls

Suppose a greedy procedure fills hours left to right, trying to create a switch at every step. It finds the maximum of eleven immediately, yet overshoots at hour ten when asked for exactly eight switches. The failure is structural: a local rule chasing more switches never uses the remaining-switch budget.

**Keep what works and replace the broken premise.** The upper bound of eleven and its attaining example remain valid; only the construction for a target count needs to change. Working backwards—fixing the number of runs first and filling their lengths afterward—directly repairs the failed eight-switch case before generalizing to every $k$.

**Protect long derivations with intermediate milestones.** When the main theorem sits several steps away, isolate an intermediate lemma that removes an actual obstruction, prove and audit its hypotheses, and reconnect it to the original claim. If two branches hold complementary ingredients, combine their verified pieces before starting over.

**Separate a fallback deliverable from settling the target.** When both a primary goal and a minimum deliverable exist, preserve the minimum early and keep working on the primary target while decisive in-scope moves fit the budget. Park a branch once further trials repeat the same information loss, record what new evidence would reopen it, and deliver cleanly at an explicit stop, a missing input, or the protected reserve.

## 4　Deepen selectively and match evidence to claim strength

What changes in Eq. (1) if the final hour wraps back to the first? On a circle, every switch on is eventually paired with a switch off, forcing an even total. Partitioning both six-hour totals into $r$ alternating runs around the ring realizes $2r$ switches, yielding

$$
\{2,4,6,8,10,12\}.
\tag{2}
$$

This compact extension explains why the boundary convention mattered in the first place. When deepening a settled answer, prioritize extensions that clarify mechanism, necessity, or governing boundaries, and store each new proposition separately from the parent claim.

### Match the test mode to the inference

Enumerating all $\binom{12}{6}=924$ balanced records confirms Eqs. (1)–(2), whereas a claim over arbitrary record lengths still demands a general construction. Logically, one admissible counterexample refutes a universal claim, while refuting existence requires ruling out every legal construction. Empirical work obeys the same discipline: separate exploratory discovery from independent confirmation, declare comparators, units, and uncertainty, and state selection rules explicitly whenever data are reused.

<!-- page -->

## 5　Modular scientific writing for human readers

Drafts become unreadable when internal research notes are dumped directly into a paper, forcing readers through dead ends before revealing the result. Draft in **reverse-reader order**: finalize figures and decisive equations first, write Results and Discussion along logical dependencies, and finish with Introduction, Conclusion, Abstract, and Title. Give each module one clear job:

| Module | Move-by-move blueprint | Readability standard |
|---|---|---|
| **Title & Abstract** | 4-move standalone arc: tension → question → verdict + mechanism → scope | Readable in isolation; separate theorems from measurements; define rare units early |
| **Introduction** | 4-paragraph funnel: intuition → prior benchmark → real gap → answer & roadmap | Cut generic textbook review; Page 1 already conveys the central argument |
| **Setup & Results** | Concept before symbol; 3-beat equations (motivate → display → interpret) | Order by logic, not chronology; open long proofs with a roadmap; offload algebra to SM |
| **Figures & Tables** | One visual, one comparison; 3-part caption: takeaway → spec & origin → reading cue | Understandable without prose; separate analytic curves, schematics, and finite data |
| **Discussion** | 4-paragraph arc: mechanism → prior comparison → constraint ablation → 2–3 boundaries | Never recap Results; show what changes when a key assumption is perturbed |
| **Conclusion** | Answer in the opening vocabulary with the governing condition or exact gap | One tight paragraph; never copy the Abstract or add new formulas or wishlists |

**Write with natural cadence.** Vary sentence length purposefully—pair a crisp claim with a developed explanation instead of stacking breathless telegraphic fragments. Strip throat-clearing, empty superlatives, mechanical antitheses, and defensive boilerplate; fold every load-bearing condition directly into the claim it governs.

## 6　Cold-read QA and three delivery options (A / B / C)

Before handoff, read the Title, Abstract, final Introduction paragraph, Figure Captions, and Conclusion back-to-back to verify identical subjects, quantifiers, signs, denominators, units, and causal scope. Then run a five-question cold read on the standalone deliverable alone: What was uncertain and why did it matter? What is concluded and under what conditions? Which calculation or proof makes it follow? What does each figure uniquely contribute? Which **earliest** sentence caused confusion or overstatement? Fix the earliest root sentence first, then inspect every rendered page at reading size.

**Three delivery options.** **Option A** (`references/pdf.md`) renders local Markdown reports and discussion papers. **Option B** (`profiles/Letter.md`) prepares journal or arXiv LaTeX manuscripts with column-width figure audits, citation checks, and standalone SM. **Option C** (`profiles/Positioning.md`) produces a post-audit literature-positioning and novelty dossier PDF—tracing problem genealogy, prior-art stopping lines, why earlier routes stalled, a 4-tier Precedent-vs-New table, and referee Q&A (standalone or paired with A/B).

<!-- page -->

## 7　Install, upgrade and common prompts

Run from the extracted kit root using Python 3.10+ (standard library only, Windows and POSIX; replace `python3` with `python` on Windows as needed):

```bash
python3 install.py ../my-inquiry --with-card
```

Edit `problem-card.md` inside the new project and open it in your agent client (or start with the worked variance card in `examples/problem-card.md`). Pass `--lang zh` for a Chinese card, or `--target .claude/skills` for another project-relative path.

**Revise only (no journal needed).** Use `$open-inquiry` to revise the abstract, introduction, discussion, and conclusion of the supplied paper following the modular writing workflow. Write for a specialist who has never seen our notes, retain load-bearing conditions and evidence locators, and return the revised text directly.

**Upgrade an existing project.** Inspect differences and save custom skill edits before replacing the skill directory atomically (existing cards and journals stay untouched):

```bash
python3 install.py ../my-inquiry --diff
python3 install.py ../my-inquiry --upgrade
```

## 8　Checkpoints, claim tracking and publishing

Save checkpoints before heavy runs, after decisive results or scope amendments, and at handoff; store detailed proofs, failed attempts, and raw outputs inside `inquiry/`. Before resuming in any new session, check the project state from the root:

```bash
python3 .agents/skills/open-inquiry/scripts/journal.py --root . status
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect
```

Rebuild a stale index with `restore`. If a newer record disappears or is damaged, `HEAD` high-water tracking enters `RECOVERY_PENDING_CONFIRMATION`, preserving earlier science while suspending stale authorization, budget, and next steps until freshly confirmed via `--confirm-recovery`.

**Track interdependent claims.** Maintain `inquiry/claims.json` when multiple lemmas feed a main target. Run `claims.py affected` before editing a premise, recheck downstream proofs and captions, record reviewed inputs in dependency order with `claims.py ack`, and verify consistency with `claims.py check`.

**Everyday commands**

- **Progress check**: Report the strongest established result, first open gap, evidence that shifted the route, and concrete next action, then continue the task.
- **Freeze and deliver**: Stop expanding scope, archive raw evidence and failed routes, write the scoped deliverable with reproduction instructions, and save the final checkpoint.
- **Publish & position**: Render discussion PDFs with `render_pdf.py` (Option A), prepare journal LaTeX via `profiles/Letter.md` (Option B), or deliver a literature-positioning & novelty dossier PDF via `profiles/Positioning.md` (Option C).
