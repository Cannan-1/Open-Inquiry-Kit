# Optional Deliverable Profile: Letter Author-Reading Edition (*Physical Review Letters* layout)

## When to Load

Load this profile **only** when the author explicitly requests a Letter laid out in *Physical Review Letters* style. **This is a formatting profile only: nothing here implies submission to, or peer review by, any journal.** These conventions capture author-reading and pre-submission standards for theoretical physics Letters—they are optional venue settings, not mandatory defaults for general research reports.

## 1. Main Narrative Arc & Writing Style

- **One unifying scientific story**: Organize the entire Letter around one central question answered cleanly from opening to close. Every theorem, construction, calculation, and figure must play an explicit narrative role; move non-load-bearing side results or technical extensions to the Supplemental Material (SM), rather than including everything that appeared during research.
- **Low entry threshold on Page 1**: Present the physical motivation, the precise question/prior context, and the main answer early on Page 1 before introducing full technical conventions.
- **Natural, direct human-author prose**:
  - Prefer direct declarative sentences and affirmative phrasing; every sentence should advance the argument rather than hedging or retracting the previous sentence.
  - Eliminate defensive filler, preemptive disclaimers for unasked objections, and repetitive formulaic contrasts (`not X, but Y`, excessive `however` / `does not necessarily imply`), while keeping every scientifically load-bearing hypothesis and domain restriction exact.
- **Single-purpose paragraphs & clear transitions**: Each paragraph performs one main job—open with its question or claim, develop the reasoning, and make section/paragraph transitions explicit so a specialist without access to internal research logs always knows *why* the argument moves to the next step.

## 2. Concept & Notation Discipline

- **Meaning before notation**: When introducing a technical concept or quantity for the first time, explain what physical or mathematical problem it solves *before* naming it or writing its symbol and equation.
- **Motivate and interpret equations**: Give motivation before key equations and physical interpretation afterward. Never overload a single sentence with model hypotheses, proof machinery, conclusion, and caveats all at once.
- **Cross-document consistency**: Synchronize every symbol, normalization, sign convention, limit order, and citation across Letter prose, equations, figure captions, and Supplemental Material. Keep core mathematical bridges visible in the Letter instead of hiding decisive logic solely in the SM.

## 3. Visible Section Hierarchy & Four-Page Budget

- **Visible standalone headings**: Do **not** rely on tiny same-size inline italic labels as the only navigation. Use formal, clearly visible headings with distinct weight and vertical spacing (without over-fragmenting). Explicitly note where this author-reading layout differs from journal production style.
- **Scannable endings**: `Discussion` and `Conclusion` must be immediately findable by scanning the page. Never leave a section heading orphaned at the bottom of a column, and avoid splitting `Discussion` immediately after its opening line.
- **Four full normal content pages**: Target **four full standard REVTeX double-column content pages**; References do **not** count toward the four pages and extend naturally onto page 5+.
- **No artificial compression**: Free space for headings, explanations, and transitions by editing content priorities—**never** by shrinking fonts, compressing line spacing, distorting figures, or packing walls of text.
- **APS length & citation audit**:
  - Recompute core word equivalents (text, equations, figures, captions) against current [APS Letter length rules](https://journals.aps.org/authors/length-guide) and report word equivalent, main-text page count, and references start page.
  - Prioritize citation quality over count: verify primary papers, exact publication metadata, DOIs/arXiv versions, and clickable links in the compiled PDF. Distinguish original foundational work, subsequent extensions, mathematical tools actually used, and contrasting/competing studies. Never cite unread sources or bundle unrelated references onto a single claim.

## 4. Four-Paragraph Discussion Blueprint

Write `Discussion` as **four continuous natural paragraphs** (never a bulleted checklist, literature dump, or repetitive summary of theorem numbers):

1. **Paragraph 1 — Direct Answer (2–3 sentences)**: Answer the central scientific question immediately, stating the established answer, its physical meaning, and its exact domain of validity. Do not re-introduce the model or list theorem numbers.
2. **Paragraph 2 — Closest Prior Work & Mechanism Comparison**: Compare directly with the closest primary prior work—what it established, predicted, or observed numerically, where the new result agrees or diverges, and **why** in terms of the actual mechanism. Attach citations next to specific claims; never caricature conditional prior work as an unconditional universal claim.
3. **Paragraph 3 — Deepened Mechanism Contrast (Constraint / Freedom / Structure)**: Advance beyond Paragraph 2 without repeating it. Explain what the newly added constraint, symmetry, interaction structure, or degree of freedom reveals relative to existing relations or bounds. Avoid empty superlatives (`more general`, `first`, `stronger`) and never cite internal audit counts as scientific evidence.
4. **Paragraph 4 — Two to Three Consequential Boundaries & Specific Next Questions**: State objectively only the 2–3 most decisive boundaries restricting extrapolation, specifying which inference each boundary limits and the concrete next question required to move past it. Do not expand into a defensive disclaimer list or introduce unrelated side projects.

## 5. Standalone Conclusion

- Follow `Discussion` with a separately headed, compact **Conclusion** (typically one tight natural paragraph).
- Synthesize what was asked, the core structural/physical mechanism behind the result, and how it updates understanding of the problem—closing the opening question cleanly while keeping established results and remaining open boundaries distinct.
- Do **not** copy-paste the Abstract or Discussion Paragraph 1, and do **not** introduce new formulas, new claims, or a fresh wishlist of open problems.

## 6. Scientific Vector Figures

- Include **at least three distinct, necessary scientific vector figures** (title, result framing, and figure count follow the science—never pad figures).
- Every figure must have one clear question, one readable conclusion, and a justified place in the narrative.
- **Caption convention**: Lead with a first sentence stating the physical/scientific takeaway, then specify variables, units, normalization, and data/formula origin. Explicitly distinguish analytic curves, schematic illustrations, and finite-size numerical measurements (keeping finite-size resolution claims honest).
- Visually inspect every figure at **actual column width** in the compiled PDF for font size, legend clarity, line/color contrast, visual overlap, and synchronization with main-text symbols.

## 7. Independently Readable Supplemental Material (SM)

- Impose **no artificial page limit** on the SM; make it independently readable and verifiable by a domain specialist without access to internal logs.
- Include complete load-bearing algebra, coordinate/normalization definitions, signed terms, error/remainder estimates, limit-exchange justifications, explicit constant dependencies (e.g., system size, interaction range, time, support), and primary citations for external mathematical tools.
- Include a **claim-to-proof index** mapping every major Letter claim to its exact proof, assumption list, and equation locator in the Letter/SM.

## 8. Cold-Read Acceptance & Publication Handoff

- Conduct a **PDF-only cold read** by a fresh domain reader (no research logs or prior discussion) who answers five concrete questions:
  1. What is the central scientific question and its exact scope?
  2. What is the main answer, and how specifically does it extend or depart from prior theory/numerics?
  3. What physical/mathematical mechanism produces the result, and why does each major section belong?
  4. Which specific sentences, symbol introductions, or paragraph transitions hinder first-read comprehension?
  5. What irreplaceable information does each figure provide, and which 2–3 boundaries limit extrapolation?
- Fix every concrete misreading, re-compile, and visually re-verify all modified pages and hyperlinks.
- Deliver in the publication handoff package: raw data, figure generation scripts, editable LaTeX/BibTeX sources, compiled Letter and SM PDFs, claim-to-proof index, brief revision & citation-audit memo, author reading guide, and verified closed-archive rebuild test.
