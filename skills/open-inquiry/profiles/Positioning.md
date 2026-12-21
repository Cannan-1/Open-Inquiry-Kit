# Deliverable Profile C: Literature Positioning, Precedent & Novelty Dossier

Load this profile after main scientific results pass technical verification ([audit](../references/audit.md)) and adversarial novelty/priority review—whenever the author requests an in-depth **Literature Positioning & Novelty Dossier** explaining where the open problem originated, how far prior work reached, why earlier routes stalled, what has precedent vs. what is genuinely new, and what pain points our work resolved.

This profile supports two entry patterns:
- **Companion Deliverable**: packaged alongside a Track A discussion paper ([pdf](../references/pdf.md)) or a Track B journal manuscript ([Letter profile](Letter.md)) to preserve full literature genealogy, precedent accounting, and referee-grade novelty defense that cannot fit inside a compact main paper.
- **Standalone Positioning Audit**: run directly on an existing manuscript, draft, or vetted result set without initializing a new research journal.

Apply the modular discipline and anti-defensive prose constraints in [writing](../references/writing.md) throughout. Ground every literature claim in verified primary texts (exact paper version, arXiv ID/DOI, and section, theorem, or equation locator); mark any inaccessible text explicitly as an unverified lead rather than a verified precedent.

---

## 1. Pre-Writing Adversarial Novelty & Priority Stress-Test

Complete three concrete checks before drafting the dossier so the positioning rests on hard diffs rather than impressionistic summaries:

1. **Stripped-Noun Cross-Field Search**: Temporarily strip domain-specific terminology down to bare objects, allowed transformations, conserved relations, dual formulations, and target inequalities. Search by both standard domain terms and equivalent abstract structures to catch precedents living under different names in neighboring fields.
2. **Matched-Condition Diff**: Place the 3–6 closest primary precedents side by side with our work across six exact axes: *object class*, *hard constraints*, *quantifiers and limit orders*, *method/machinery*, *exact theorem or observation*, and *exact stopping line*. Pinpoint the earliest assumption or step where our work diverges.
3. **Hostile Referee Attack**: Challenge every claimed novelty from the perspective of a skeptical referee:
   - *Is this a special case or straightforward corollary of a known theorem?*
   - *Does the result depend on silently weakening a hard constraint or shifting a convention?*
   - *Is the decisive construction, inequality, or diagnostic an existing tool applied to a nearby setting?*
   Resolve each attack with exact equation, hypothesis, or countermodel differentials. Downgrade any claim that does not survive the attack into *Borrowed Machinery* or *Bridge / Tightening* before writing.

---

## 2. Seven-Module Dossier Contracts (Modules P1–P7)

Organize the dossier into seven strictly scoped modules. Each module carries one analytical job, hands a clean state to the next module, and enforces explicit prohibitions.

### Module P1 — Executive Positioning Verdict
- **Role**: Give a busy reader, collaborator, or referee the complete positioning coordinates on Page 1.
- **Internal Moves**:
  1. One crisp opening paragraph tracing: *where the open problem originated → the exact line where prior work stopped → the decisive structural increment our work establishes → the pain point resolved*.
  2. A compact **Headline Positioning Anchor** table comparing *Our Main Result* against the *Closest Precedent* and *Exact Structural Separation*.
- **Handoff**: Sets the coordinates; subsequent modules unpack the genealogy, landscape, obstruction, and audit ledger without repeating the opening summary.
- **Forbidden**: Generic literature praise, vague novelty slogans (*"bridges a crucial gap"*), or defensive apologies.
- **Pass Gate**: Reading Page 1 alone, can a specialist name the closest prior paper, state what it proved, and state the single structural condition our work changed?

### Module P2 — Problem Genealogy & Pain-Point Origin
- **Role**: Trace exactly where the open problem came from in the literature and why it became a real pain point for the field.
- **Internal Moves**:
  1. *Primary Genealogy*: Follow the logical chain from foundational papers through the exact conjecture, open remark, numerical anomaly, or unclosed lemma that crystallized the problem—citing exact versions, sections, and theorem/equation numbers.
  2. *Pain-Point Anatomy*: Diagnose what actually hurts in practice or theory (e.g., an unverified extrapolation from finite numerics, a broken scaling prediction, a rigidity conjecture blocking model classification, or an ambiguity between asymptotic approach and exact attainment).
- **Handoff**: Hands a sharp, sourced statement of the pain point to Module P3.
- **Forbidden**: Textbook history unrelated to the exact question, citing secondary review summaries in place of primary texts, or fabricating consensus without primary citations.
- **Pass Gate**: Can a reader open the cited primary paper at the given equation/theorem number and see the exact problem statement and tension?

### Module P3 — Prior-Art Landscape & Exact Stopping Lines
- **Role**: Map what previous researchers actually accomplished and draw the precise boundary where each line of attack stopped—combining a visual route/mind-map with a structured comparison matrix so a reader grasps the entire landscape in one glance.
- **Internal Moves**:
  1. *Group by Methodological Lineage, Not Chronology*: Organize prior work into 3–5 distinct technical routes (e.g., perturbative expansions, exact finite-size numerics, variational bounds, symmetry/Ward-identity arguments, algorithmic reductions).
  2. *Prior-Art Visual Route Map / Mind-Map (recommended for PDF delivery)*: Draw a clean left-to-right mind-map or branching tree (as a reproducible `.svg` vector diagram for PDFs, or vector `.pdf` in LaTeX) radiating from the **Central Open Problem** → each **Methodological Lineage** → its **Exact Stopping Wall** (`✕`, naming the missing bridge or failed regime) → where **Our Route** bypasses the wall (`✓`). Keep node labels concise (≤ 6–8 words per node), use a restrained 2–3 color palette (neutral ink for prior routes, muted gray/red for stopping walls, one accent color for our bypass), and accompany it with a 3-part caption ([writing](../references/writing.md) Module F).
  3. *Prior-Art Matrix (mandatory)*:

| Work & Exact Locator | Method / Machinery | Covered Class & Conditions | Exact Result Established | Exact Stopping Line (First Unresolved Step) |
|---|---|---|---|---|
| Primary ref (version, Thm./Eq.) | Core tool used | Admissible objects, symmetry, regime, limits | Proved/observed verdict | Precisely what remained unproved or untested |

  4. *Lineage Synthesis*: One tight paragraph per route explaining what its machinery extracts cleanly and where that machinery loses the decisive information.
- **Handoff**: Hands exact stopping lines to Module P4 so P4 can explain *why* they held.
- **Forbidden**: Paper-by-paper chronological lists (*"Author A (2018) did X. Author B (2020) did Y."*), raw ASCII art inside a PDF deliverable, overcrowded spaghetti diagrams, caricaturing conditional prior theorems as universal claims, or omitting key hypotheses under which prior results hold.
- **Pass Gate**: Looking only at the P3 diagram and Prior-Art Matrix, can a specialist immediately see each prior route and its concrete *exact stopping line* without hunting through prose?

### Module P4 — Obstruction Anatomy: Why Nobody Closed It Before
- **Role**: Give a genuine technical explanation for why the gap persisted across prior literature.
- **Internal Moves**: Classify the actual obstruction(s) into concrete structural causes (use only the causes supported by evidence):
  1. *Concept or definition coupling* — earlier formulations bundled distinct constraints together (e.g., approximate vs. exact saturation, average-case vs. worst-case, fixed total vs. local ordering).
  2. *Misleading special-case or finite-size trend* — the most accessible models, standard perturbations, or small system sizes systematically exhibit the opposite behavior, reinforcing a false expectation.
  3. *Cross-field tool barrier or order loss* — standard field methods discard the decisive order, cancellation, or invariant, while the required dual, quotient, or certificate lives in another subfield.
  4. *Unnoticed controllable freedom* — prior constructions implicitly froze a degree of freedom (interaction body-number, boundary convention, geometry, or non-diagonal coupling) that the original hard constraints actually left free.
- **Handoff**: Hands the diagnosed obstruction mechanism directly to Modules P5 and P6.
- **Forbidden**: Dismissive filler (*"previous studies overlooked this"*, *"nobody thought to check"*), speculation unsupported by the mathematical/empirical structure, or blaming prior authors.
- **Pass Gate**: Does the obstruction explanation predict *why* the specific prior routes in Module P3 failed at their exact stopping lines?

### Module P5 — Precedent vs. New Contribution Ledger
- **Role**: Deliver an airtight, visually scannable accounting separating borrowed machinery from genuine novelty—the centerpiece of post-audit positioning.
- **Internal Moves**:
  1. Classify every load-bearing component of our work into exactly four tiers:
     - **Tier 1 — Established Precedents & Borrowed Machinery**: Existing theorems, inequalities, constructions, identities, or diagnostics reused or adapted from literature, with exact source locators and exact adaptation steps.
     - **Tier 2 — Substantive Bridges, Tightening & Analytic Explanations**: Closing unproved assumptions in prior arguments, upgrading finite numerical evidence into class-wide theorems, tightening bounds, or analytically explaining prior numerical trends.
     - **Tier 3 — Genuinely New Contributions**: New constructions, counterexample families, structural theorems, mechanisms, or discriminating observables with no direct precedent in the checked literature, specifying which prior inference they overturn or establish.
     - **Tier 4 — Remaining Open Frontier**: Stronger or adjacent claims that remain `OPEN` after our work, naming the exact obstruction still standing.
  2. *Precedent-to-Novelty Visual Map / Mind-Map (recommended for PDF delivery)*: Pair the audit table with a clean layered diagram or radial/left-to-right mind-map (`.svg` vector figure) separating **Tier 1 (Precedents & Borrowed Tools)** → **Tier 2 (Bridges & Explanations)** → **Tier 3 (New Contributions)** → **Tier 4 (Open Frontier)**, using directional arrows to show exactly which existing precedents feed into each bridge or new result and where the boundary of remaining open problems sits.
  3. *Precedent-vs-New Audit Table (mandatory)*:

| Component / Result | Tier | Closest Precedent & Locator | Exact Structural Delta (What Changed) | Our Evidence Locator |
|---|---|---|---|---|
| Claim, lemma, construction, or observable | Tier 1 / 2 / 3 / 4 | Source + exact Thm./Eq. (or none in checked scope) | Exact hypothesis, mechanism, or scope difference | Main / SM Thm., Eq., or Fig. |

- **Handoff**: Hands the audited novelty ledger to Module P6 (impact synthesis) and Module P7 (referee Q&A).
- **Forbidden**: Inflating Tier 1/2 adapters into Tier 3 breakthroughs, burying genuine Tier 3 mechanisms inside humble boilerplate, raw ASCII art in PDFs, or omitting Tier 4 open boundaries where they restrict the headline claim.
- **Pass Gate**: Could a hostile referee inspect the P5 visual map and every Tier 3 row, open the cited closest precedent, and immediately verify the exact mathematical or empirical separation?

### Module P6 — What We Solved & How It Reshapes the Map
- **Role**: Connect our verified contributions back 1-to-1 to the pain points (P2) and stopping lines (P3–P4), showing concretely what changed for the field.
- **Internal Moves**:
  1. *Pain-Point Resolution Map*: Pair each pain point from P2 with the exact Tier 2/3 result that resolves it (positive proof, admissible counterexample family, analytic explanation of an anomaly, exact equality vs. asymptotic boundary, or new readout).
  2. *Map Revision*: Explain which prior conjecture, rule of thumb, or classification rule must now be revised, and which surviving regimes remain intact.
  3. *Reusable Payoff*: Identify what transferable construction, proof bridge, or diagnostic observable another researcher can immediately apply to adjacent problems.
- **Handoff**: Hands a coherent big-picture synthesis to Module P7.
- **Forbidden**: Copy-pasting the paper's Abstract or Results section verbatim, or extrapolating claims beyond the audited object class.
- **Pass Gate**: Every pain point named in Module P2 is explicitly accounted for as *resolved*, *reframed*, or *sharply bounded as OPEN*.

### Module P7 — Adversarial Novelty Q&A & Primary Source Ledger
- **Role**: Pre-arm the author for peer review, seminars, and paper framing, while anchoring every citation in one auditable ledger.
- **Internal Moves**:
  1. *Top 3–5 Tough Referee Challenges & Matched-Condition Rebuttals*: Write each realistic challenge in sharp, unvarnished referee voice, followed by a concise, evidence-anchored rebuttal citing exact equations, assumption diffs, or degeneration checks. Note plainly when a challenge tightened our final claim wording.
  2. *Primary Source Ledger (mandatory)*: Consolidated table listing every verified primary source (`Reference | Version / DOI / arXiv | Verified Locator | Role: Foundational / Direct Extension / Borrowed Tool / Contrasting Benchmark`), plus one factual line recording the literature search date, domain terms, and stripped-noun search formulations checked.
- **Handoff**: Ready for direct reuse when drafting a manuscript's Introduction (P2–P3), Discussion (P2–P3), Cover Letter, or Response to Referees.
- **Forbidden**: Softball fake questions, unverified citations, or defensive disclaimers apologizing for finite search coverage.
- **Pass Gate**: Every external claim in Modules P1–P7 traces to a verified row in the Primary Source Ledger.

---

## 3. Prose Discipline: Neither Hype Nor Defensive Apology

Enforce all seven hard constraints from [writing](../references/writing.md) Section 2, with particular attention to positioning prose:
- **Ban hype**: Never write *"first ever"*, *"groundbreaking"*, *"paradigm-shifting"*, or *"completely settles the field"*. State the exact theorem, counterexample, or mechanism delta instead.
- **Ban defensive self-sabotage**: Never pad the dossier with anxious disclaimers (*"this review cannot claim completeness"*, *"we make no claim of superiority"*, *"readers should not overinterpret"*). State the verified search date, scope, and exact matched-condition differences once in clean, factual prose.
- **Keep terminology synchronized**: Use the exact same symbols, theorem labels, and assumption names as the main paper or report so the dossier can be read directly alongside it.

---

## 4. PDF Delivery & Referee Cold-Read QA

- **Default PDF Output (Discussion-Paper Renderer)**: Render the dossier as a clean standalone single-column PDF (e.g., `deliverables/literature-positioning.pdf`) using [pdf](../references/pdf.md) and [render_pdf.py](../scripts/render_pdf.py).
  - Place explicit `<!-- page -->` breaks so wide tables (`Prior-Art Matrix`, `Precedent-vs-New Audit Table`, `Primary Source Ledger`) and visual diagrams sit cleanly within the `496.8 pt` text measure without awkward row splits or horizontal overflow. Keep table cells concise so every column stays comfortably readable at `10.2 pt`.
  - Generate P3 (Prior-Art Route Mind-Map) and P5 (Precedent-to-Novelty Visual Map) as crisp, self-contained `.svg` vector graphics via small reproducible Python scripts stored alongside the manuscript (never raw ASCII boxes), and verify zero overlapping boxes, clipped text, or illegible labels at final display width.
- **LaTeX Companion Option**: When accompanying a Track B journal submission ([Letter profile](Letter.md)), the dossier may alternatively be compiled via LaTeX using the project's shared `.bib` file and cross-reference labels.
- **Referee Cold-Read Check**: Before finalizing, run the visual QA and cold-read check in [delivery](../references/delivery.md) from a skeptical referee's perspective, verifying four gates:
  1. Does Page 1 immediately make clear where prior art stopped and what changed?
  2. Is every borrowed ingredient honestly separated from genuinely new contributions?
  3. Does the obstruction anatomy explain *mechanically* why earlier routes stalled?
  4. Do all tables, equation locators, and primary citations render cleanly with zero overflow or broken references?
