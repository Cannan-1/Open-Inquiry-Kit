# Open Inquiry User Guide

*For Theoretical Physics, Mathematics, and Theoretical Computer Science: From Finding a Question to Reproducible Delivery*

This guide explains how a human researcher and an AI agent collaborate over a well-posed open problem: checking primary sources and theorem hypotheses, alternating between bounded exploratory derivation and discriminating tests, auditing candidate proofs independently, maintaining crash-recoverable disk checkpoints, and delivering a standalone report or manuscript ready for human reading and reproduction.

**Target Scope**: Both this guide and the `$open-inquiry` skill are built specifically for **open problems in theoretical physics, mathematics, theoretical computer science (TCS), and small-scale quantitative theory**—where claims have exact definitions, quantifiers, limits, and verifiable analytical proofs, exact certificates, counterexamples, or discriminating finite computations. The workflow was distilled from a multi-round theoretical physics research project and Letter-format manuscript delivery (not submitted for peer review) (see [`showcase/fqh-letter/`](../showcase/fqh-letter/)), and independently blind-tested on a weighted-ring spectral-gap problem ([`validation/transfer/report.pdf`](../validation/transfer/report.pdf)).

An inquiry may produce a complete proof (`PROVED`), an explicit counterexample (`REFUTED`), a **closed proof under explicitly stated extra hypotheses** (`CONDITIONAL`), or a sharper remaining obstruction (`OPEN`). **Any unclosed proof MUST remain `OPEN`, never `CONDITIONAL`; process completion and scientific resolution are always judged separately.**

### Four Things to Do First

1. **Choose a claim you genuinely care about**: Attach the primary paper, version/revision, and exact theorem or equation locator. If you only have a broad direction, start with Mode 0 scoping to compare 2–4 concrete candidates.
2. **Lock hard conditions and answer criteria**: Specify every definition, symmetry, normalization, quantifier, and order of limits that must never be relaxed, plus what counts as a valid proof or refutation.
3. **Set budget and reserve upfront**: Define compute, time, or usage caps and explicitly reserve margin for **independent audit, figures, and cold-read delivery**.
4. **Launch with a structured problem card**: Install the skill, populate `problem-card.md`, review whether the agent's initial plan captures the real scientific tension, and guide only when evidence changes scope.

### Division of Responsibilities

| Role | Core Responsibilities |
|---|---|
| **Researcher (You)** | Choose worthwhile scientific questions; set hard conditions, budget, and delivery criteria; judge scientific significance; read, verify, and decide publication. |
| **Research Agent** | Execute primary literature checks, bounded exploration, discriminating derivations/calculations, independent audit, disk checkpoints, and readable delivery; retain unfavorable data and failed routes. |
| **Joint Decision** | Ambiguity of purpose, relaxing any hard condition, expanding budget, re-confirming authorization after checkpoint damage, or shifts in scientific value. |

**Reading Path**: Looking for a problem? Read sequentially from Chapter 1. Already have a concrete question? Jump to Chapter 3 and Appendix B. Consult Chapters 4–5 during execution, and Chapter 6 when reviewing a deliverable.

---

## Chapter 1. Finding a Worthwhile Open Problem

A strong open problem begins with a structural relation you actually want to understand: given global invariants or symmetries, how tightly do they constrain a local response or spectral gap? Does a clean numerical scaling law reflect a universal mechanism, a hidden hypothesis, or an artifact of a restricted model subclass? Either a positive or negative answer should change a theoretical inference, classification, or complexity claim.

### Start from Literature Where You Can Judge Significance

Start with papers you have read carefully, models you know deeply, or genuine tensions you have encountered. Watch for conjectures in main text, generalizations in Discussion sections, silent extra assumptions in appendices, and unproved steps repeatedly cited by follow-up papers. Search keywords like `conjecture`, `remains open`, `we expect`, or `not known` are only entry leads—always verify their exact meaning in context.

Reviews, talks, rumors, or model suggestions can surface leads, but the next step is always **locating the primary text**, checking latest revisions, errata, and direct follow-ups, and recording the search date. *"Not found in this search as of [date]"* is an auditable fact; it never automatically upgrades into a universal claim about an entire field.

### Look for Unclosed Structural Gaps

Two high-yield openings recur across theoretical physics, mathematics, and TCS:

- **Conclusions broader than existing evidence**: Numerics cover only finite sizes or one interaction subclass while the claim discusses an entire phase; an inequality is verified on special wavefunctions or homogeneous graphs and extrapolated to general objects; an algorithm bound holds on average-case inputs without a worst-case proof. Confirm the discrepancy exists before judging whether it is a genuine gap.
- **Nearby conditions never proved equivalent**: Same topological phase, same spectrum, identical low-order response, or asymptotic vanishing vs. exact zero—separating conflated conditions often yields crisp rigidity theorems, classifications, or constructive counterexamples.

### Ask Which Degrees of Freedom Remain Unfixed

List every quantity fixed by the hypotheses, then inspect what remains free: interaction range, body number, boundary conditions, geometry, higher-order correlations, edge-weight distributions, or adversarial input distributions. Seek a **controlled admissible deformation** that probes whether the target observable moves—while remaining open to the opposite outcome, where conservation laws, positivity, or rigidity prevent independent variation.

Never presuppose that finding a counterexample is the only worthwhile goal. A clean physical picture or algebraic identity can equally lead to a positive proof or sharper classification. You do not need the full solution upfront—only at least one affordable step that yields genuine discriminating information or reveals new structure.

> **Case-Study Insight**: In the fractional quantum Hall study archived in `showcase/fqh-letter/`, external leads only initiated reading; the actual researchable problem emerged after returning to the primary text, checking exact hypotheses, and separating asymptotic approach from exact saturation. What transfers across domains is turning a vague lead into an exact, falsifiable claim.

---

## Chapter 2. Turning a Candidate into a Problem Card

Draft 2–4 candidate questions and select the sharpest, highest-value entry. Compare candidates along four honest dimensions without fabricating fake numerical scores:

| Dimension | Question to Answer |
|---|---|
| **Scientific Value** | What changes under a positive vs. negative answer? Who changes a model, proof strategy, or measurement interpretation? |
| **Precision** | Can the object class, hard conditions, quantifiers, and limit order be stated unambiguously? Do words like "universal" or "local" have operational definitions? |
| **Discriminating Entry** | Is there a known benchmark, solvable limit, zero model, controlled deformation, or independently verifiable finite computation? |
| **Budget Fit** | Within available compute and quota, can we eliminate at least one major uncertainty—even if the full claim remains `OPEN`? |

### Six Sections of a Complete Problem Card

The bundled template `examples/problem-card.template.md` (copied automatically with `install.py --with-card`) covers six sections:

1. **Core Question & Primary Source**: Exact proposition, paper version/theorem locator, and why either answer matters.
2. **Hard Conditions & Exact Scope**: Object/model class, symmetries, normalizations, units, instance-fixed vs. family-uniform constants, and exact order of limits.
3. **Answer Criteria**: Scope required for `PROVED`; admissibility conditions required for `REFUTED`; strict boundary that `CONDITIONAL` requires a **closed proof under explicit extra hypotheses**, while any unclosed proof stays `OPEN`.
4. **Existing Materials & Known Leads**: Verified special cases, unverified notes, local code/data, and failed attempts—labeled separately.
5. **Budget & Permission Boundaries**: Compute/time/usage caps, **audit and delivery reserve**, allowed local/network actions, and author-only decisions.
6. **Desired Deliverable**: Standalone PDF report, technical Markdown + proof notes, reproducible code archive, or optional Letter author-reading edition (`profiles/Letter.md`).

### When to Pause Before Investing Heavily

Pause and refine before launching long runs if key terms lack operational definitions, the main bottleneck is missing inaccessible private data, the draft merely restates a known theorem in different notation, or neither positive nor negative outcomes carry clear scientific meaning.

---

## Chapter 3. Starting an Inquiry

Once the skill is installed (see Appendix B for exact commands and verified client scope), choose one of two entry modes.

### Five Minimal Inputs to Provide

1. **Question & primary source**: Exact statement plus key theorem/equation locators.
2. **Hard conditions**: Definitions, model classes, and limit orders that must never be relaxed.
3. **Prior knowledge**: Clearly separated into verified facts, unverified leads, local code, and ruled-out routes.
4. **Budget & permissions**: Total cap, audit/delivery reserve, allowed environment/network scope, and escalation red lines.
5. **Deliverable target**: Format, reproducibility requirements, and how you plan to audit the output.

### Mode 1: Starting from a Concrete Problem Card

Save your card at `problem-card.md` in the project root, start your CLI client, and send:

```text
/goal Use $open-inquiry to investigate and deliver per problem-card.md. Begin execution.
```

You may add explicit operating reminders if desired: *"Verify the problem card and save checkpoint 1 first. Use discriminating tests at major branch decisions and resource commitments, while bounded exploratory derivations are welcome within a small explicit cap. Preserve all raw data and failed routes, honor the reserve, separate PROVED/REFUTED/CONDITIONAL/OPEN strictly, and deliver a readable report with reproduction instructions."*

### Mode 0: Starting from a Broad Direction (Scoping First)

When you do not yet have a locked proposition, allocate a small scoping budget first:

```text
$open-inquiry I am interested in [phenomenon / paper / conjecture]. Enter scoping mode: verify primary sources, propose 2–4 concrete candidates comparing scientific value, unfixed degrees of freedom, first discriminating action, and budget fit, and draft problem-card.md for my approval before running heavy calculations.
```

### Grant Tactical Autonomy While Locking Scientific Boundaries

Do not micromanage every lemma, subagent, or solver step. Ask only that major branch decisions and significant compute investments state what competing explanations they separate, and that open-ended exploratory derivations declare an explicit small budget cap upfront. New evidence may reshape technical strategy—it must never quietly redefine what counts as an answer.

---

## Chapter 4. Judging Whether Research Is Actually Progressing

Measure progress strictly by **what substantive uncertainty was eliminated or what testable structure was uncovered**—never by file counts, lemma counts, runtime, or reviewer headcount. At major milestones, a strong status update answers three questions: what is the sharpest open gap, what will the next step discriminate (or what bounded structure is being explored), and how will the outcome change the plan?

### 1. Separate Approaching Equality from Exact Closure

Making an error arbitrarily small does not prove exact zero in a single admissible object. An approximating sequence certifies exact attainment **only** if an admissible limit object exists inside the class, preserves every hypothesis, and converges in the target observable.

- Pushing a tighter estimate counts as progress only when it crosses an explicit threshold (e.g., preserving sign at intermediate-value endpoints, making a remainder smaller than the main signal, or enabling compactness). Otherwise, pivot to nullspace or realizability conditions.

### 2. Break Degeneracy with Sensitive Probes and Zero Models

When two competing explanations agree on a scalar control test, switch to an observable that separates them—such as another symmetry/charge sector, off-diagonal phase, polarization, operator ordering, boundary condition, or an adversarial TCS gadget.

In perturbative or asymptotic expansions, expand the **entire observable** (including normalization, background, boundary/contact terms, and parameter-dependent generators) and check the combined expression on an exact zero/control model where cancellations are forced by identity, so sign errors cannot hide behind nonnegative terms.

### 3. Enforce Three Levels of Computational Evidence

| Epistemic Level | What It Establishes | Examples |
|---|---|---|
| **1. Measured finite object** | Empirical pattern on tested finite instances (`EMPIRICAL_SUPPORT` only). | Finite-size eigenvalue scans, Monte Carlo curves, empirical timing sweeps. |
| **2. Exact finite certificate** | Deductive fact about a specific finite object. | Exact matrix with rational/integer minor, interval enclosure, symbolic identity, verified finite counterexample. |
| **3. Target-class conclusion** | General claim over the authorized class (`PROVED`/`REFUTED`/`CONDITIONAL`). | Requires an explicit bridge (embedding, uniform bound, variational principle, scaling limit, or reduction); a single admissible counterexample directly refutes an explicit finite universal claim. |

Watch logical direction carefully: full rank modulo one prime certifies nonzero rank over $\mathbb{Q}$, whereas zero modulo one prime does **not** prove zero over $\mathbb{Q}$. Keep status labels strict: **any unclosed proof remains `OPEN`; only a complete, closed proof under explicitly stated extra hypotheses earns `CONDITIONAL`.**

### 4. Preserve Unfavorable and Unexpected Results

Sign flips, discretization disagreement, or counter-intuitive finite-size trends are high-value evidence. Save all raw inputs/outputs and inspect three causes before discarding anything: estimator definition differences, whether finite resolution even reaches the asymptotic regime (tightening solver tolerance cannot fix insufficient system size), and whether the target conjecture itself is false. Never cherry-pick sizes or parameters to make a plot look clean.

### 5. Require Purpose for Side Branches and Independent Audit

Every side branch must state its role (direct answer, necessary condition, ruling out a subclass, or observable criterion); failed routes must record what new evidence would reopen them. For load-bearing derivations or counterexamples, run a two-pass audit: first **withhold the proposed proof** so a fresh context reconstructs from primary definitions, then provide the frozen proof for adversarial attack to locate the **first invalid implication**. Reviewer count, votes, hashes, or exit code `0` never certify a theorem.

---

## Chapter 5. Intervening, Pausing, and Safe Recovery

### Routine Check-Ins: Ask Only Three Things

> *"Report only: confirmed conclusions so far, the sharpest unclosed step, and what the next action will discriminate (or what bounded structure you are exploring). Then continue the goal."*

### Amending Scope Mid-Run

When changing requirements, state explicitly **which prior requirements are superseded, which remain active, and whether budget or deadlines changed**, and have the agent record the updated authorization in a new checkpoint before continuing. Label speculative ideas explicitly as *"candidate only—do not invest yet"* so compaction or session resumption cannot resurrect canceled goals.

### Pausing, Resuming, and Authorization-Rollback Protection

In interactive Codex CLI, `/goal`, `/goal pause`, and `/goal resume` manage active goals; always checkpoint before pausing. After a disconnect or fresh session, run `codex resume` if available, or start a fresh session and send the recovery prompt (Appendix B).

**Critical Safety Mechanism (`RECOVERY_PENDING_CONFIRMATION`)**: If the newest checkpoint record or one of its archived evidence blobs is damaged, `journal.py restore` recovers only the older intact checkpoint's **scientific evidence**—it **never** reactivates the older checkpoint's `authorization`, `budget`, or `next` fields (preventing stale budgets or canceled scopes from silently overriding later user corrections). Those three control fields are marked `[SUSPENDED]`, `verify` continues to fail, and plain `save` is rejected until live authorization, remaining budget, and next steps are re-confirmed and committed with `--confirm-recovery`.

### Budget Discipline & Human-Only Decisions

- **Protect the reserve**: Always account for spend against the **original** budget pool; a new session, crashed job, or stale meter never grants fresh budget.
- **No mechanical turn caps**: Continue while high-value discriminating steps or bounded structural derivations remain within budget; deliver once settled or upon hitting the delivery reserve.
- **Always reserved for the author**: Relaxing hard conditions, adding budget, shifting core scientific purpose, confirming recovery after checkpoint damage, and any external publication or disclosure.

---

## Chapter 6. Reading, Auditing, and Closing a Deliverable

A finished deliverable must let a peer who has **never read the research journal** grasp the exact question, answer, mechanism, boundaries, and reproduction path without reconstructing the story from raw logs.

### Four-Step Human Review Order

1. **Verify question, answer, and scope**: Confirm the delivered verdict answers your exact question without quietly weakening quantifiers or hard conditions.
2. **Read the mechanism and figures**: Understand *why* the result holds and what irreplaceable information each figure provides (analytic curve vs. schematic vs. finite measurement).
3. **Audit the weakest bridge and independent reviews**: Follow in-text proof locators to inspect the load-bearing lemmas, external theorem hypothesis maps, and how audit objections were resolved.
4. **Test the reproduction entry and open boundaries**: Verify that the standalone deliverable itself names raw data locations and a concrete reproduction command, and that remaining open problems are sharp enough to start a next round.

### Four-Part Deliverable Package

| Artifact | What You Verify With It |
|---|---|
| **Final Report or Manuscript (PDF/MD)** | Exact question, verdict, mechanism, valid domain, and key boundaries. |
| **Proofs & Audit Ledger (`inquiry/`)** | Load-bearing dependencies, external hypothesis maps, independent objections, and revisions. |
| **Data & Reproducible Sources** | Raw inputs/outputs, computation & figure scripts, editable TeX/MD sources, and reproduction command. |
| **Final Checkpoint (`.research-journal/STATE.md`)** | Final status, budget ledger, failed routes, and sharpest remaining open questions. |

### Closing a Round Cleanly

- **When scientifically settled**: Double-check quantifiers against the original card, freeze the strongest valid result with clean boundaries, and list natural follow-up questions separately.
- **When still `OPEN`**: Deliver a sharp residual proposition—which subclasses were ruled out, which exact hypotheses remain unproved, which candidates failed admissibility, and what single discriminating action comes next. Never hide an open gap behind vague optimism or raw volume of notes.

---

## Appendix A. Optional Letter Profile (*Physical Review Letters* layout)

Loaded **only** when explicitly requested via `skills/open-inquiry/profiles/Letter.md` (an optional Letter-format profile borrowing *Physical Review Letters* layout conventions — no submission or peer review is implied; not the default for general reports):

- **Narrative arc & direct prose**: One unifying scientific question from Page 1 onward; mature, affirmative declarative sentences stripped of defensive hedging while keeping load-bearing hypotheses exact; single-purpose paragraphs with explicit transitions.
- **Concept-before-notation & visible headings**: Explain the physical/mathematical problem before naming symbols or writing equations; keep symbols, signs, and citations synchronized across Letter, captions, and Supplement; use clearly visible standalone headings (not tiny inline italic labels) so `Discussion` and `Conclusion` are instantly scannable with no orphaned headings at column bottoms.
- **Four full normal REVTeX double-column content pages**: References follow after page 4; recompute word equivalents under current APS length rules; adjust content priority rather than shrinking fonts or line spacing; verify primary citations and clickable PDF links.
- **Four-paragraph Discussion + standalone Conclusion**: Paragraph 1 directly answers the core question and domain in 2–3 sentences; Paragraphs 2–3 compare directly with closest prior work and deepen the mechanism contrast through the added constraint/freedom (never a literature dump or empty superlatives); Paragraph 4 states 2–3 decisive boundaries and specific next questions; a short standalone `Conclusion` synthesizes the takeaway without copying the Abstract or opening a new wishlist.
- **Vector figures, independent SM & cold read**: At least 3 necessary vector figures checked at final column width (caption opens with takeaway, then variables/units/normalization/source); unlimited-length, independently readable Supplemental Material with complete algebra, constant dependencies, limit exchanges, and claim–proof index; accepted via a **5-question PDF-only cold read**.

---

## Appendix B. Quick Start, Recovery, `verify` Scope & Verified Clients

Synchronized with `README.md` and `VALIDATION.md`.

### 1. Verified Client Runtime vs. Path-Compatible Clients

- **End-to-end verified**: **WSL / Linux Codex CLI** (native `skills/list` discovery, `codex exec` / `codex exec resume` blind audit, cross-context disk recovery, and a **9-second read-only** TUI `/goal` startup check—which does **not** guarantee multi-hour unattended long-running stability).
- **Installation-path compatible only**: `--target .claude/skills` installs cleanly for Claude Code or other `SKILL.md` clients, but their runtime discovery and multi-session recovery have **not** been end-to-end tested here.

### 2. Install & Launch (Python 3.10+, POSIX)

```bash
project_dir="$HOME/research/my-first-inquiry"
mkdir -p "$project_dir"
git -C "$project_dir" init -q
python3 install.py "$project_dir" --with-card
```

Edit `$project_dir/problem-card.md`, enter the directory, start `codex` (confirming folder access on first open), and send:

```text
/goal Use $open-inquiry to investigate and deliver per problem-card.md. Begin execution.
```

### 3. Manual Checkpoint Inspection & Exact Scope of `verify`

Resume prompt for a fresh session: `$open-inquiry Recover from the latest valid checkpoint. Inspect workspace divergence, new authorizations, live jobs, and remaining original budget before continuing.` Manual audit commands:

```bash
python3 .agents/skills/open-inquiry/scripts/journal.py --root . status
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect
python3 .agents/skills/open-inquiry/scripts/journal.py --root . restore
```

- **What `verify` checks**: Highest-numbered record has no newer damaged checkpoints ahead of it, matches canonical JSON SHA-256 and sequence filename, has intact `inline` blobs and valid `hash-only` metadata, and matches `STATE.md` byte-for-byte. It does **not** check live working-tree edits (use `inspect`), older historical records, mathematical truth, or external API quotas.
- **Resolving `RECOVERY_PENDING_CONFIRMATION`**: Re-verify live authorization, remaining budget, and next step, then save with `save - --base <N> --confirm-recovery`.

---

## References

1. OpenAI, *Long-running work* & *Slash commands in Codex CLI*: <https://learn.chatgpt.com/docs/long-running-work> · <https://learn.chatgpt.com/docs/developer-commands?surface=cli>
2. OpenAI, *Build skills*: <https://learn.chatgpt.com/docs/build-skills>
3. OpenAI, *AGENTS.md*: <https://learn.chatgpt.com/docs/agent-configuration/agents-md>
4. APS, *Physical Review Letters Length Guide*: <https://journals.aps.org/authors/length-guide>
