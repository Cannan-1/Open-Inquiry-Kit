# Modular Scientific Writing & Revision Workflow

Write for an informed reader in the field who has never seen your notes, derivations, or research journal. Treat a manuscript as a system of **strictly scoped prose modules**: each section owns one cognitive step, hands a clean state to the next section without repeating itself, and speaks with direct scientific authority inside its exact domain.

Match the author's language, voice, and requested venue. Keep internal logs, audit labels, and workflow mechanics strictly out of reader-facing prose.

---

## 1. Pre-Writing Architecture: Spine, Module Matrix & Drafting Order

### 1.1 Lock the Four-Part Narrative Spine
Before drafting any prose, write four plain sentences in your working notes (not copied verbatim into the paper):
1. **Reader expectation & tension** — What an informed specialist currently expects from familiar theory or prior data, and where that reasoning becomes fragile.
2. **Exact answer** — What was proved, refuted, constructed, or measured, with exact quantifiers, comparators, units, and regime.
3. **Load-bearing mechanism** — The single decisive construction, identity, variational bridge, or experimental contrast that makes the answer follow.
4. **Governing boundary** — The specific assumption whose perturbation or removal materially changes the conclusion.

### 1.2 Select Active Modules by Deliverable Genre
Compose the manuscript only from the modules the genre requires—do not force a 2-page note into a full-paper skeleton or leave a full manuscript without explicit structural boundaries:

| Deliverable Genre | Active Module Stack | Partitioning Rule |
|---|---|---|
| **Short Technical Note (1–3 pp.)** | Title → Abstract (optional for 1 p.) → Motivation & Question → Core Result & Proof → Brief Discussion/Conclusion | Merge Setup into Core Result; keep Discussion to 1 paragraph if no deeper counterfactual adds value. |
| **Journal Letter (4 pp. + SM)** | Title → Abstract → Intro (compact) → Setup & Main Results (narrative-first) → 4-Para Discussion → Conclusion → Independent SM | Follow [Letter profile](../profiles/Letter.md); keep every decisive bridge visible in main text and offload routine algebra to SM. |
| **Full Research Article** | Title → Abstract → 4-Para Intro → Setup & Notation → Modular Results (by logical dependency) → Verification / Numerics → 4-Para Discussion → Conclusion → Appendices | Split Results into numbered topical subsections; pair every long proof with an upfront Proof Strategy. |
| **Targeted Revision (Edit-Only)** | Edit *only* the requested sections (e.g., Abstract, Intro, Discussion, Conclusion) | Preserve unchanged sections' symbols, equation labels, and citations; synchronize claims across all touched and untouched sections. |
| **Literature Positioning Dossier (Option C)** | Modules P1–P7: Verdict → Genealogy & Pain Points → Prior-Art Matrix → Obstruction Anatomy → Precedent-vs-New Ledger → Resolution Map → Referee Q&A | Follow [Positioning profile](../profiles/Positioning.md) after technical and adversarial novelty review; deliver standalone or paired with a main paper. |

### 1.3 Reverse-Reader Drafting Order
Never draft a paper from top to bottom in lab-notebook order. Build from the hardest evidence outward:
1. **Figures, tables, and key displays** (freeze what the evidence actually proves or measures).
2. **Main text vs. Appendix/SM split** (decide which bridges stay in the narrative and which verifications move out).
3. **Setup, Results & Proof Narrative** (order strictly by logical dependency).
4. **Discussion** (interpret mechanism, compare prior work, and test boundaries once results are fixed).
5. **Introduction** (reconstruct the expectation and structural gap that lead naturally into those exact results).
6. **Conclusion, Abstract, and Title** (compress the finished argument into aligned, standalone framing).

---

## 2. Hard Constraints Against Defensive & AI-Slop Writing

LLM drafts frequently fail human readability not from technical errors, but from **defensive hedging, unasked disclaimers, meta-narration, and choppy rhythm**. Enforce these seven hard constraints across every module:

| Failure Pattern | What It Looks Like (Forbidden) | Mandatory Structural Fix |
|---|---|---|
| **1. Preemptive retraction** | Making a broad claim, then immediately apologizing: *"We prove X, although this does not necessarily imply Y and remains subject to caveats Z."* | **State the exact domain up front in the subject**, then make the claim cleanly and declaratively inside that domain: *"For rapidly decaying radial pair Hamiltonians, X holds because..."* |
| **2. Unasked-objection strawmen** | *"One might object that..."*, *"Care must be taken not to overinterpret..."*, *"We do not claim that..."* | Delete any sentence whose sole job is denying a claim you never made. Address a misreading *only* when the preceding result would genuinely tempt a real specialist into it—and resolve it positively by stating what *does* hold. |
| **3. Disclaimer laundry lists** | Ending Discussion or Conclusion with 5–8 anxious caveats (*"Second, finite size... Third, other models... Fourth, future work..."*). | **Hard cap: at most 2–3 consequential scientific boundaries**, placed only in Discussion Paragraph 4. Each must name (a) the exact inference it blocks and (b) the specific proof, calculation, or measurement required to cross it. Ban generic limitations (*"more general settings"*, *"larger samples"*, *"future work is needed"*). |
| **4. Workflow & audit leakage** | *"To ensure rigor, we self-checked..."*, *"Within our compute budget..."*, *"No independent reviewer audited..."* | Reader prose reports **scientific evidence and logic only**. Keep audit labels, verification counts, and resource accounting strictly inside `inquiry/` and `.research-journal/`. |
| **5. Meta-narration & throat-clearing** | *"In this section, we will now investigate..."*, *"It is worth noting / interesting to observe that..."*, *"As we have shown above..."* | Open every section and paragraph directly with the **scientific claim, question, or mechanism**. Delete announcements of what the prose is about to do. |
| **6. Mechanical antithesis & tics** | Compulsive *"not X, but Y"*, *"rather than X, it is Y"*, empty superlatives (*"novel"*, *"crucial"*, *"comprehensive"*), or starting every second sentence with *"However,"* / *"Importantly,"*. | State what *is* true affirmatively. Reserve contrast markers (`however`, `by contrast`, `yet`) strictly for genuine logical reversals where an explicit expectation from the prior sentence breaks. |
| **7. Telegraphic walls vs. monster clauses** | Extreme A: ten clipped 7-word sentences in a row (*"A holds. B fails. C varies."*). Extreme B: a 65-word sentence cramming hypotheses, method, equation, result, and caveats together. | **Calibrated cadence**: pair a crisp topic claim (10–18 words) with a developed explanatory sentence carrying explicit causal syntax (`because`, `which forces`, `leaving`). One logical move per sentence; split *setup → statement → meaning*. |

---

## 3. Section-by-Section Module Contracts

Every module below specifies its **Role**, **Internal Moves**, **Handoff Contract**, **Forbidden Content**, and **Pass Gate**. Respect module boundaries strictly—do not let one module leak into another's job.

### Module A — Title
- **Role**: Let a scanning specialist identify the exact object, fixed regime, and finding in under five seconds.
- **Internal Moves**: Specific subject + concrete finding or sharp question + only the qualifier whose removal would falsify the claim.
- **Forbidden**: Empty wrappers (*"On Some Properties of…"*, *"A Study of…"*, *"Towards…"*), private abbreviations, or cute metaphors that hide the subject.
- **Pass Gate**: Removing any single word either breaks grammar or makes the claim strictly broader than what is proved.

### Module B — Abstract (4-Move Standalone Arc)
- **Role**: Transform a reader who knows only the field into someone who knows the tension, exact verdict, core mechanism, and governing scope—without reading a single sentence of the main text.
- **Internal Moves (one cohesive paragraph)**:
  1. *Fixed context & tension* — Name the system, observable, or decision and the familiar inference at stake.
  2. *Sharp question* — Pin down what remains undetermined under the stated fixed constraints.
  3. *Verdict & mechanism* — Deliver the exact result with concrete verbs (*proves*, *attains*, *excludes*, *measures*), preserving implication direction, quantifiers, comparators, units, and uncertainty—immediately followed by the one-sentence idea or construction that makes the result credible to an expert.
  4. *Scope & consequence* — State the decisive domain condition and what the result changes for theory, modeling, or measurement.
- **Handoff**: Completely self-contained; shares terminology and exact numbers with the main text without depending on main-text definitions.
- **Forbidden**: Undefined local symbols or uncommon units, equation numbers, vague claims (*"we analyze and provide insights"*), citations (unless the entire paper tests one named prior bound), or defensive hedges.
- **Pass Gate**: Delete the rest of the paper. Can a specialist state the verdict, distinguish a theorem from a finite measurement, name the mechanism, and identify the scope? Cut any sentence that could appear unchanged in an unrelated paper.

### Module C — Introduction (4-Paragraph Funnel)
- **Role**: Give the reader a compelling intellectual reason to care about the question, calibrate exact prior knowledge, expose the true logical gap, and hand off smoothly to the first formal definition.
- **Internal Moves**:
  1. *Paragraph 1 — Setting & Reader Intuition*: Introduce the concrete physical, mathematical, or empirical phenomenon and reconstruct why a competent specialist would naturally expect a particular outcome.
  2. *Paragraph 2 — Closest Prior Benchmark*: State what the nearest primary results actually prove or observe, under what exact conditions, with citations placed directly beside the claims they support. Never caricature a conditional prior result as an unconditional claim.
  3. *Paragraph 3 — The Structural Gap*: Identify the exact logical step where prior inference relied on an unstated assumption, left a degree of freedom unconstrained, or lacked a bridge from special cases to the target class.
  4. *Paragraph 4 — This Work (Answer, Key Idea & Entry)*: State the main answer early (no mystery-novel suspense), preview the central mechanism or representation that overcomes the obstacle, and close with a sentence that flows directly into the first setup or calculation.
- **Handoff**: Assumes the reader read the Abstract only as a preview; hands off to Setup/Results with the question, benchmark, and gap fully established so later sections never repeat motivation.
- **Forbidden**: Generic textbook history (*"Since the dawn of quantum mechanics…"*), boilerplate section-by-section roadmaps (*"The remainder of this paper is organized as follows: Section II presents…"*—use only in long multi-part articles where navigation genuinely demands it), or hiding the main answer until Discussion.
- **Pass Gate**: Delete any background paragraph—if the question, benchmark, and gap remain equally clear, leave it deleted. Verify that Page 1 alone already communicates the central question and main answer.

### Module D — Setup, Model & Notation
- **Role**: Fix the exact mathematical or empirical arena once, at minimum cognitive cost, so Results can flow cleanly without stopping to clarify conventions.
- **Internal Moves**:
  1. *Concept before symbol*: Explain what a quantity measures or what constraint an object enforces *before* introducing its symbol or equation.
  2. *Conventions at point of first impact*: Fix admissible object class, normalization, sign conventions, units, limit orders, and sampling/measurement protocol where they first matter.
  3. *Operational link*: Connect the formal target explicitly to the motivating question from the Introduction.
- **Handoff**: Receives the intuitive question from Intro; delivers frozen definitions and conventions to Results.
- **Forbidden**: Dumping a wall of 20 unused symbols up front (introduce auxiliary notation only when it is about to be used), burying sign/limit conventions in an appendix, or smuggling proof steps into definitions.
- **Pass Gate**: Can a reader check admissibility of a candidate object or compute the primary observable using only this module, without guessing a sign, denominator, or limit order?

### Module E — Results, Methods & Proof Narrative
- **Role**: Carry the reader through the decisive logic—why each step is taken, what it proves or measures, and how the pieces assemble into the main verdict—without drowning the narrative in routine algebra.
- **Internal Moves**:
  1. *Logical dependency order*: Sequence theorems, constructions, and measurements by logical dependence, never by chronological research history. Mention a failed approach *only* if its failure reveals a necessary condition or eliminates a competing mechanism.
  2. *Proof Roadmap (for multi-step arguments)*: Open every substantial derivation with a 2–4 sentence strategy overview naming the key bridge (e.g., variational test vector, quotient representation, dual certificate, or induction invariant) so readers grasp the architecture before checking details.
  3. *3-Beat Equation Discipline*:
     - **Before the display**: state the exact question or step the equation resolves.
     - **The display**: keep notation clean, reference numbers aligned, and symbol definitions adjacent.
     - **After the display**: translate into plain prose what became possible to infer (scaling, sign, cancellation, or bound).
  4. *Epistemic separation*: Keep finite witnesses, exact finite certificates, asymptotic bounds, and empirical measurements cleanly separated in distinct claims. In empirical work, separate hypothesis-generating exploration from independent confirmatory tests and state sample, comparator, estimator, units, and uncertainty.
- **Handoff**: Uses frozen conventions from Setup; hands established facts, explicit equations, and mechanism handles to Discussion.
- **Forbidden**: Re-explaining paper motivation, hiding load-bearing bridges solely inside an Appendix/SM, pasting raw code dumps or unmotivated algebraic chains into main prose, or prematurely speculating on broad implications (save for Discussion).
- **Pass Gate**: If a specialist skips every routine algebraic step and reads only the theorem statements, Proof Roadmaps, and post-equation interpretations, can they still verify why the main verdict holds?

### Module F — Figures & Tables (Standalone Visual Module)
- **Role**: Deliver one consequential comparison visually so that scanning figures and captions alone reconstructs the paper's core arc.
- **Internal Moves**:
  - *Visual design*: One figure = one comparison. Use shared axis scales across comparable panels, exact symbol/color synchronization with main text, restrained data accents, and direct curve labels over cluttered legends where clarity improves.
  - *3-Part Caption Formula*:
    1. **Lead takeaway** (Sentence 1): direct declarative statement of the scientific conclusion shown.
    2. **Specification**: axes, variables, units, normalization, held-fixed parameters, and explicit distinction among analytic curves, schematics, and finite numerical or empirical data points.
    3. **Reading cue**: the exact crossing, slope, separation, or residual the reader should notice.
- **Handoff**: Referenced at the exact narrative beat in Results where the visual resolves a tension; never introduced after its conclusion has already been assumed.
- **Forbidden**: Decorative or redundant plots, mismatched axis scales hiding magnitude differences, unlabelled units, or captions that merely read out axis titles (*"Plot of y versus x"*).
- **Pass Gate**: Cover the entire main text and read only the figures and captions. Do you recover the main comparison, what was held fixed, and which curve is theory vs. measurement?

### Module G — Discussion (4-Paragraph Analytical Arc)
- **Role**: Advance understanding *beyond* the bare proof or measurement—extracting mechanism, confronting prior work, stress-testing governing assumptions, and charting exact scientific boundaries.
- **Internal Moves (four continuous paragraphs for full papers/Letters; compress to 1–2 paragraphs in a short note only when no deeper counterfactual exists)**:
  1. *Paragraph 1 — Direct Synthesis & Mechanism (2–3 sentences)*: Reconnect to the opening question and state what changed in understanding through the decisive mechanism, without re-introducing the model or listing theorem numbers.
  2. *Paragraph 2 — Mechanism-Level Confrontation with Prior Work*: Compare directly against the closest prior theory or numerics on matched conditions—stating where they agree, where they diverge, and *why* structurally.
  3. *Paragraph 3 — Constraint & Counterfactual Ablation*: Put a load-bearing assumption to work. Remove, restore, or perturb one structural feature (boundary condition, symmetry, resource cap, interaction range, or population mix) and explain what weakens, survives, or reverses. If competing explanations remain alive, derive a concrete observable that separates them.
  4. *Paragraph 4 — Consequential Boundaries & Specific Next Questions*: State strictly the 2–3 boundaries that genuinely limit extrapolation, specifying which inference each restricts and the exact calculation, theorem, or measurement needed to move past it.
- **Handoff**: Receives verified results from Module E; hands a mature, contextualized interpretation to Conclusion.
- **Forbidden**: Recapping Results paragraph by paragraph, introducing new unproved data/claims before showing them in Results, bulleted disclaimer checklists, empty superlatives, or citing internal audit counts as evidence.
- **Pass Gate**: Temporarily delete the entire Discussion. If the reader loses only a repetition of Results, rewrite Discussion around genuine mechanism contrast and counterfactual ablation.

### Module H — Conclusion (Compact Loop Closure)
- **Role**: Close the narrative loop cleanly in one memorable takeaway using the reader's original vocabulary.
- **Internal Moves (one tight paragraph)**:
  1. Answer the opening question directly in the conceptual language the reader brought to Page 1.
  2. Carry through the single condition that governs when that answer holds or changes.
  3. End on one warranted scientific consequence, testable prediction, or (for an `OPEN` target) the exact remaining missing implication—and stop immediately.
- **Handoff**: Closes the arc opened in Intro Paragraph 1 without reopening technical machinery.
- **Forbidden**: Copy-pasting the Abstract or Discussion Paragraph 1, introducing new formulas or new claims, or tacking on a defensive caveat list or generic future-work wishlist.
- **Pass Gate**: Read Intro Paragraph 1 and Conclusion side by side. Does Conclusion answer the exact question Intro asked, in matching vocabulary, with zero new promises?

### Module I — Main Text vs. Appendix / Supplemental Material Partition
Keep main prose clean by enforcing an explicit cut between narrative load-bearing steps and technical completeness:

| Keep in Main Text | Offload to Appendix / Supplemental Material (with Exact Locator) |
|---|---|
| Core definitions, conventions, and limit orders affecting main claims | Full coordinate transforms, normalization algebra, and boilerplate identities |
| Theorem statements, Proof Roadmaps, and decisive logical bridges | Multi-page case splits, routine lemma verifications, and error-term bookkeeping |
| Minimal constructive witness or counterexample showing *why* it works | Exhaustive parameter tables, convergence sweeps, and auxiliary solver checks |
| Figures answering one primary scientific comparison | Diagnostic figures, alternative estimator checks, and sensitivity grids |
| Matched-condition comparisons with closest primary literature | Extended literature tables and complete Claim-to-Proof Index (see [Letter profile](../profiles/Letter.md)) |

---

## 4. Paragraph-Level Micro-Architecture

Apply modularity inside every paragraph—not just across section headings:
1. **Single job per paragraph**: Each paragraph executes one identifiable move (state a claim, establish a lemma bridge, run a counterfactual, or contrast a prior mechanism). If a paragraph tries to do two unrelated jobs, split it.
2. **3-slot internal structure**:
   - *Opening slot*: State the paragraph's controlling claim or question upfront (topic-first).
   - *Development slot*: Provide the derivation step, construction, data anchor, or mechanism comparison that earns that opening sentence.
   - *Handoff slot*: Close with the inference gained and an explicit logical hook (shared subject, causal link, or sharp question) into the next paragraph.
3. **Zero teleportation**: A specialist reading sequentially should never wonder *"why did we suddenly jump to this quantity?"* Make every transition carry an explicit dependency (*"Because the boundary term vanishes only when…, we next evaluate…"*) rather than relying on cosmetic glue words (*"Furthermore,"*, *"Moreover,"*, *"Additionally,"*).

---

## 5. Four-Pass Modular Revision Pipeline

Run four targeted passes in sequence before handoff—never mix structural surgery with sentence-level copyediting:

1. **Pass 1 — Structural & Modularity Audit**
   - Verify each section obeys its Module Contract (Section 3) and passes its Pass Gate.
   - Delete cross-module duplication (e.g., motivation leaked into Results, Results repeated in Discussion, Abstract echoed in Conclusion).
   - Relocate non-load-bearing algebra and secondary diagnostics to Appendix/SM with exact locators.
2. **Pass 2 — Anti-Defensive & Anti-AI-Slop Cut**
   - Scan systematically for all seven banned patterns in Section 2: preemptive retractions, unasked-objection strawmen, disclaimer laundry lists, workflow/audit leakage, meta-narration openers, mechanical `not X, but Y` / superlative tics, and choppy telegraphic walls.
   - Fold every real domain condition cleanly into the subject or premise of the claim it governs, then let the sentence stand declaratively without apologizing.
3. **Pass 3 — Cadence, Concept-Before-Symbol & Notation Polish**
   - Verify every symbol is motivated conceptually before first use, every display equation obeys the 3-beat rule, and no single sentence overloads multiple logical moves.
   - Smooth sentence-length variation and paragraph handoffs; replace loose wording that smuggles in unstated models (for example, do not write *"expected successes"* for a deterministic algebraic threshold).
4. **Pass 4 — Cross-Module Synchronization & Cold Read**
   - Read **Title + Abstract + Final Intro Paragraph + Figure Captions + Discussion P1/P4 + Conclusion** back-to-back. Confirm identical subjects, quantifiers, signs, denominators, units, causal direction, time scales, and uncertainty.
   - Verify compression safety (no dropped assumption, sign convention, counterexample, or error bar when tightening a draft) and exact evidence locators for every headline claim.
   - Execute the visual QA and five-question fresh-reader cold read in [delivery](delivery.md), repairing the *earliest* sentence that caused any misreading before fine-tuning style. For layout and compilation rules, follow [pdf](pdf.md) or [Letter profile](../profiles/Letter.md).
