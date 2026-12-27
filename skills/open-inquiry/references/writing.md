# Modular Scientific Writing

Write for a specialist colleague who knows the field and has never seen your notes or journal. Match the author's language, voice and venue. Let the scientific argument determine length and section grouping—merge or omit sections when a short note needs less, and preserve existing passages that already work. For a targeted edit, touch only requested passages, preserve notation, equation labels, citations and attribution, and flag out-of-scope conflicts explicitly.

## 1. Architecture & Module Roles

For a new paper or substantive revision, first [choose what belongs](mainline.md) (deletion test + alternative openings). Draft from hard evidence outward: freeze figures/tables and the main-vs-supplement cut first, then Setup and Results in logical dependency order, then Discussion, Introduction, Conclusion, Abstract and Title.

| Module | Cognitive Role & Handoff | Pass Check |
|---|---|---|
| **Title** | Name object, regime and concrete finding (or sharp question) without empty wrappers (*"A Study of…"*). | Removing any qualifier would broaden the claim beyond proof. |
| **Abstract** | Standalone 4-move arc: tension → sharp question → exact verdict + 1-sentence mechanism → governing scope. Explain uncommon units; separate theorem, witness and measurement. | Readable alone with zero undefined local symbols or equation numbers. |
| **Introduction** | Recover a plausible expectation from cited primary work, expose the exact step where prior inference breaks, and state our answer and core idea early. | Page 1 states the benchmark, structural gap and answer without textbook preambles. |
| **Setup** | Motivate each quantity by its role *before* introducing its symbol. Fix object class, signs, units, normalizations, limit orders and selection rules at first impact. | Admissibility and observables are computable without guessing conventions. |
| **Results & Proofs** | Order by logical dependency. Open long derivations with a short Proof Strategy naming the key bridge. Frame displays in 3 beats: purpose before → clean equation → consequence after (never reading symbols aloud). | Skipping routine algebra still leaves every decisive implication clear. |
| **Figures & Tables** | One visual = one legible comparison at final width. 3-part caption: declarative takeaway → varied/fixed parameters, units, uncertainty and theory vs. data marks → reading cue. | Figures and captions alone reconstruct the primary comparison. |
| **Discussion** | Advance beyond summarizing Results: explain mechanism, compare closest prior work under matched assumptions, test a counterfactual/boundary perturbation, and state at most 2–3 consequential boundaries with what crosses each. | Deleting Discussion would lose mechanism and counterfactual insight, not just a recap. |
| **Conclusion** | Answer the opening question in Page-1 terms, carry the governing condition, and end on a consequence, prediction or precise open gap. Merge into Discussion if a separate section would repeat it. | Matches Intro's opening question with zero new formulas or wishlists. |
| **Supplement / Appendix** | Offload coordinate algebra, case splits, error bookkeeping, diagnostics and the Claim-to-Proof Index ([Letter profile](../profiles/Letter.md)), keeping core definitions and load-bearing bridges in main text with exact pointers. | Specialist can verify every step independently without internal logs. |

## 2. Anti-Defensive & Anti-AI-Slop Discipline

Eliminate seven LLM failure modes across all prose:
1. **No preemptive retractions** (*"We prove X, although this does not imply Y…"*): put the exact domain in the grammatical subject upfront, then state X declaratively.
2. **No unasked-objection strawmen** (*"Care must be taken not to overinterpret…"*): resolve only genuine specialist ambiguities, using the concrete fact that holds.
3. **No disclaimer laundry lists**: cap limitations at 2–3 consequential boundaries that alter an inference; ban generic *"future work / larger samples"* boilerplate.
4. **No workflow or audit leakage**: keep `SELF_CHECK`, checkpoint numbers and budget accounting strictly out of reader prose.
5. **No throat-clearing or empty commentary** (*"In this section we investigate…"*, *"It is worth noting…"*): open paragraphs directly with the claim, question or variable.
6. **No compulsive antithesis or hype** (reflexive *"not X, but Y"*, *"novel"*, *"crucial"*): write affirmatively; reserve `however` for genuine logical reversals.
7. **Natural cadence, earned transitions**: one job per paragraph (controlling opening → evidence/derivation → handoff hook). Link adjacent paragraphs via the shared variable, question or causal step (`because`, `which forces`), varying rhythm naturally instead of stacking clipped 6-word sentences or 60-word clauses.

- **English example:** Replace *"It is worth emphasizing that our method is not universally superior"* with *"At equal training time the error fell by two points; at equal update count the two intervals overlapped."*
- **中文例子：** 把 *“这一结果深刻揭示了边界条件的重要性”* 改为 *“把首尾接起来后，每一次开机都对应一次关机，所以切换次数只能是偶数。”* 若前文已讲清因果，直接删去原句。

## 3. Synchronization Pass

Read Title, Abstract, Intro close, main claims, captions, Discussion and Conclusion together. Align quantifiers, signs, denominators, units, causality, uncertainty and evidence locators; repair the *earliest* sentence that permits an unintended stronger inference. Complete handoff checks via [delivery](delivery.md), [pdf](pdf.md) or [Letter profile](../profiles/Letter.md).
