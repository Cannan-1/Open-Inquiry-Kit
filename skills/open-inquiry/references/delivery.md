# Deliver a Readable, Reproducible Result

## When to Load

Load this module when the decisive claim is settled (proved, refuted, or sharply bounded as `OPEN`), marginal tests repeat prior information, or remaining resources reach the delivery reserve.

## 1. Organize Around One Question

1. **Lead with the verdict and exact scope**: State the question, exact answer (or sharpest remaining open obstruction), and the precise object class/assumptions where it holds.
2. **Explain mechanism before technical algebra**: Present the core physical, mathematical, or algorithmic mechanism, then the weakest bridge and key boundaries.
3. **Make proofs navigable**: Use visible section headings, single-purpose paragraphs, and plain meaning before introducing heavy notation.
4. **Anchor every major claim**: Attach an explicit proof, equation, or artifact locator to every substantive claim. Bind comparisons with prior literature to the exact theorem or mechanism using primary citations.

## 2. Figures, Tables, and Reproducibility

- For every figure or table, state explicitly:
  1. what scientific point the reader should learn;
  2. variables, units, and normalization;
  3. source data or formula, distinguishing analytic curves, schematics, and finite measurements.
- Include inside the **standalone deliverable itself**:
  - the locator for raw data/code, and
  - a concrete reproduction command or entry point so a reader does not need the internal journal to verify numbers or rebuild figures.
- Provide editable sources (e.g., `.tex`, `.md`, figure scripts, raw data) alongside rendered outputs.

## 3. Match the Requested Format

- Follow the author's specified deliverable format:
  - Short standalone report (PDF or Markdown) with key proof(s) and informative figure(s);
  - Full paper/manuscript (if the author explicitly requests *Physical Review Letters* layout for a Letter, load [Letter profile](../profiles/Letter.md));
  - Structured proof notes, formal artifact, or reproducible code + technical report.

## 4. Visual Check and Cold-Read Verification

1. **Inspect actual rendered output**:
   - For PDFs/documents, compile cleanly and visually inspect **every page and every figure at final display/column width**.
   - Check for clipped text, overlapping markers or boundary symbols (e.g., a small positive data point colliding visually with an excluded-zero endpoint—resolve with a direct value label, inset, or scale adjustment), illegible legends, and broken hyperlinks or cross-references.
   - For Markdown/code deliverables, verify clean rendering and execute the documented reproduction command from a clean state.
2. **Conduct a Cold Read**:
   - Provide a fresh reader **only** the final standalone deliverable—never the research journal or conversation history. (Use a fresh subagent/session if available; if unavailable, follow the honest `SELF-CHECK` disclosure rule from [audit](audit.md).)
   - Ask the reader to restate in their own words: (a) the exact question and scope, (b) the main answer and quantifiers, (c) the core mechanism, (d) what each figure/table adds, and (e) how to locate raw data and reproduce the results.
   - Fix every concrete misreading, ambiguity, or visual flaw, re-render, and re-verify every modified page.

## 5. Archive and Final Handoff

- Archive editable sources, raw evidence, assumptions, independent audit & cold-read comments, failed routes, reproduction receipts, and final checksums.
- Save a final verified checkpoint via [state](state.md).
- Report **process/delivery completion** and **scientific status** (`PROVED` / `REFUTED` / `CONDITIONAL` / `OPEN`) as separate explicit items.
- Reserve authorship, external submission, and publication decisions strictly to the author.
