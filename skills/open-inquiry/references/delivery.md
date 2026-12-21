# Standalone Delivery, Visual QA & Cold Read

## 1. Decide When to Deliver

Deliver when the authorized target is settled, an explicit freeze or stop is requested, the protected delivery reserve is reached, or a genuine blocker prevents further in-scope progress. Before closing an unresolved target as `OPEN`, run [persistence](persistence.md). When a credible result is in hand and budget permits, check [deepening](deepening.md) before finalizing. Always reserve time for verification, writing polish, and visual inspection.

---

## 2. Assemble the Standalone Deliverable

1. **Choose the deliverable track (Option A, B, C, or a combination)**:
   - Apply the modular section workflow and anti-defensive prose pass in [writing](writing.md) for all papers, reports, dossiers, and revisions.
   - **Option A — Discussion paper / technical report PDF**: render local Markdown via [pdf](pdf.md).
   - **Option B — Journal Letter / arXiv LaTeX edition**: load [Letter profile](../profiles/Letter.md) and compile with the venue's `.tex` toolchain.
   - **Option C — Literature positioning & novelty dossier PDF**: after technical audit and adversarial priority review, load [Positioning profile](../profiles/Positioning.md) to deliver a standalone or companion PDF detailing problem genealogy, prior-art stopping lines, why earlier routes stalled, a Precedent-vs-New audit table, pain points resolved, and tough referee Q&A.
   - For a writing-only revision or standalone Option C positioning review, return the finished deliverable cleanly without initializing a research journal; include an edit memo only if requested.
2. **Keep the deliverable self-contained**:
   - Lead with the subject and exact verdict; anchor every headline claim to its supporting equation, theorem, source, or measurement.
   - For quantitative or computational projects, package editable sources, raw inputs, figure scripts, and a single runnable reproduction entry point so an outside reader never needs the internal journal to verify numbers or rebuild outputs.
   - Keep `.research-journal/` metadata, internal audit labels, failed-run logs, and process notes in project records—never leak them into reader-facing prose. Keep user-supplied attribution intact.

---

## 3. Publication-Grade Visual & Technical QA

Inspect actual compiled outputs before declaring delivery complete:
- **Page-by-page visual check at final display/column width**: Inspect every rendered page and figure for clipped text, orphaned headings, awkward page breaks, overlapping curve labels or boundary markers (for example, a small positive point colliding visually with an open-zero endpoint), illegible legends, and broken hyperlinks or cross-references.
- **Clean reproduction check**: Execute the documented build or reproduction command from a clean state and confirm outputs match reported numbers, figures, and citations.

---

## 4. Five-Question Cold-Read Acceptance

When authorized and available, pass **only** the finished standalone deliverable (never internal logs or conversation history) to a fresh reader. In a single-context run, perform an explicit cold read from the perspective of the target audience. Test five concrete questions without hinting at the intended answers:

1. **Question & scope**: What was uncertain, for what exact class of objects or data, and why did it matter?
2. **Verdict & conditions**: What is the strongest supported conclusion, and under what exact conditions or boundaries does it hold?
3. **Decisive mechanism**: Which calculation, proof bridge, or comparison makes that conclusion follow?
4. **Visual contribution**: What irreplaceable information does each figure or table provide?
5. **First friction or misreading**: Which *earliest* sentence, symbol introduction, unit, or transition caused confusion or invited an inference stronger than the evidence supports?

Repair the earliest misleading sentence first, propagate any change consistently across the Title, Abstract, Captions, Discussion, and Conclusion, re-render, and re-verify every modified page. For **Option C** positioning dossiers, also verify the four referee gates in [Positioning profile](../profiles/Positioning.md) (exact prior stopping line, strict precedent-vs-new separation, structural obstruction anatomy, and clean wide-table rendering).

---

## 5. Close the Research Record

For research projects, archive the final deliverable, editable sources, raw evidence, failed routes, review notes, and remaining gaps in the project directory. Record `status`, `audit`, and `delivery` separately in the final checkpoint via [state](state.md) (marking `delivery: DELIVERED`—with `stop_reason` if `status` is `OPEN`—when the requested deliverable is handed over) and run `journal.py verify`. Writing-only requests require no journal.
