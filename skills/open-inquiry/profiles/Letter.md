# Publication Profile: Journal Letter & LaTeX Manuscript Edition

Load this profile when the author requests a journal-style Letter (e.g., *Physical Review Letters* / REVTeX double-column layout) or a publication-grade LaTeX manuscript paired with Supplemental Material. Apply the modular structure in [writing](../references/writing.md) first, then enforce the publication standards below. This is a formatting and editorial profile—authorship, submission, and publication decisions always remain with the author.

---

## 1. Narrative Discipline & Page-1 Accessibility

- **One unifying scientific story**: Organize the entire main text around a single central question answered cleanly from opening to close. Every theorem, construction, calculation, and figure must play an explicit narrative role; relocate side results and routine technical extensions to the Supplemental Material (SM).
- **Low entry threshold on Page 1**: Establish the physical or mathematical motivation, the closest prior benchmark, the structural gap, the main answer, and the core mechanism on Page 1 before deploying full technical notation.
- **Visible section navigation**: Use clearly visible standalone headings with clean vertical spacing rather than relying solely on tiny inline italic run-in labels. Never leave a heading orphaned at the bottom of a column or split `Discussion` immediately after its opening line; keep `Discussion` and `Conclusion` immediately scannable.

---

## 2. Length, Column Layout & Typesetting Rules

- **Venue template vs. reading edition**:
  - For a formal journal or arXiv build (such as REVTeX `prl` / `prb` or another requested `.tex` class), follow the venue template directly. For a *PRL*-style Letter, target **four full double-column content pages** (References extend naturally onto page 5+, with optional End Matter where appropriate).
  - For an internal reading or preprint draft before journal formatting, you may use the single-column discussion layout in [pdf](../references/pdf.md) if the author prefers it.
- **No artificial compression**: Free space by tightening priorities and moving secondary algebra to the SM—**never** by shrinking body fonts, crushing line spacing, distorting figure aspect ratios, or creating walls of dense text.
- **Length audit (when submission readiness is requested)**: Compute venue word equivalents (body text, display equations, figures, and captions—e.g., current APS Letter length guidelines) and record main-text page count, word equivalent, and reference start page in the project notes.

---

## 3. Discussion & Conclusion Structure

- **Four-paragraph Discussion**: Follow Module G of [writing](../references/writing.md) strictly as four continuous natural paragraphs:
  1. *Direct Answer* (2–3 sentences: established answer, scientific meaning, and exact domain of validity).
  2. *Closest Prior Work & Mechanism Comparison* (matched-condition comparison explaining agreements and divergences mechanically).
  3. *Deepened Mechanism Contrast* (what the newly identified constraint, symmetry, interaction structure, or degree of freedom reveals beyond Paragraph 2).
  4. *Consequential Boundaries & Specific Next Questions* (only the 2–3 boundaries that restrict extrapolation and the concrete step needed to cross each).
- **Standalone Conclusion**: Follow Discussion with a compact, separately headed **Conclusion** (one tight natural paragraph) closing the opening question without copying the Abstract or Discussion Paragraph 1, and without introducing new formulas or a generic wishlist.

---

## 4. Publication-Grade Vector Figures

- Use vector graphics (`.pdf` or `.svg`) for all analytic curves, schematics, and plots; include only as many figures as the scientific argument genuinely earns.
- Apply the 3-part caption formula in [writing](../references/writing.md) (lead scientific takeaway → exact variables, units, normalization, and curve/data origin → reading cue).
- Inspect every figure **at actual column width** (single-column vs. full-width double-column) in the compiled PDF: verify font legibility relative to body text, legend clearance, color/line contrast, non-overlapping markers and boundary endpoints, and exact symbol synchronization with main-text equations.

---

## 5. Citation Quality Audit

- Prioritize precision over citation count: verify primary papers, exact publication metadata, DOIs/arXiv versions, and clickable hyperlinks in the compiled PDF.
- Assign each citation an explicit role—foundational work, direct extension, mathematical tool actually invoked, or contrasting study—and place citations right beside the specific claims they support.
- Never cite unread sources or bundle unrelated references behind a single generic clause.

---

## 6. Independently Readable Supplemental Material (SM)

- Impose no artificial page limit on the SM; write it so a domain specialist can verify every step without access to internal research logs.
- Include a **Claim-to-Proof Index** mapping every major main-text claim to its exact proof, assumption list, and equation/section locator across the main text and SM.
- Supply complete load-bearing algebra, coordinate and normalization definitions, signed terms, error/remainder estimates, limit-exchange justifications, explicit constant dependencies, and primary citations for external tools.
- Synchronize every symbol, sign convention, limit order, equation label, and citation across main text, figures, and SM.

---

## 7. Clean Build & Publication Handoff

- **Isolated rebuild check**: Compile the manuscript in a clean directory (e.g., `latexmk -pdf -interaction=nonstopmode main.tex`) and confirm zero undefined citations/references, clean layout on every page, and working internal/external hyperlinks.
- **PDF-only cold read**: Run the five-question fresh-reader audit in [delivery](../references/delivery.md) on the compiled PDF alone, fix the earliest sentence causing any misreading, recompile, and visually re-verify all modified pages.
- **Handoff package**: Deliver editable LaTeX/BibTeX sources, raw data, figure-generation scripts, compiled main and SM PDFs, the Claim-to-Proof Index, and a clean reproduction entry point.
