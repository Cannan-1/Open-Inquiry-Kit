# Deliverable Profile C: Literature Positioning & Novelty Dossier

Use after technical verification ([audit](../references/audit.md)) and the [precedent derivation test](../references/novelty.md) to deliver an in-depth **Literature Positioning, Precedent & Novelty Dossier**—either paired with an Option A/B manuscript or run standalone on an existing paper without creating a journal. Follow [writing](../references/writing.md) for prose. Cite verified primary sources (version, DOI/arXiv, exact theorem/equation locator), mark inaccessible leads as unverified, keep disputed claims visible, and never speculate about earlier authors' personal motives.

## 1. Pre-Writing Priority Stress-Test

1. **Direct reduction ([novelty](../references/novelty.md)):** Translate conventions, normalizations, duals and limit orders at the *strongest* closest precedent, and actively try to derive our claim as an equivalence or short corollary to expose the first step requiring new work.
2. **Stripped-noun search & matched diff:** Search abstract structures across neighboring subfields; compare closest precedents across object class, hard constraints, quantifiers/limits, method, established theorem and first uncovered case.
3. **Skeptical referee check:** Downgrade any step reducible to known tools or silent constraint relaxation into borrowed machinery or bridging before drafting.

## 2. Dossier Architecture (Modules P1–P7)

Adapt grouping to the verified evidence (omit unsupported subsections; enforce zero artificial paper quotas), keeping the visual and tabular anchors in **P3** and **P5** crisp:

- **P1. Executive Verdict (Page 1):** Closest precedent, exact structural delta, pain point resolved, and any unresolved priority or open boundary—paired with a compact *Headline Positioning Anchor* comparison table.
- **P2. Problem Genealogy & Pain Points:** Trace the exact conjecture, tension, numerical anomaly or missing implication to primary passages (flagging author-posed questions explicitly) and state what inference it blocked.
- **P3. Prior-Art Landscape & Exact Stopping Lines (Route Mind-Map + Matrix):**
  - Group verified works by *methodological lineage* rather than chronology.
  - **Visual Route Mind-Map (`.svg` or vector `.pdf` in full PDF dossiers):** Branch from *Central Question → Methodological Routes → Exact Stopping Lines (`✕`, first uncovered case / order loss) → Our Bypass (`✓`)*, showing only demonstrated connections with concise labels and a 3-part caption.
  - **Prior-Art Matrix:** `Work & Locator | Method | Covered Class & Conditions | Established Result | First Uncovered Case`.
- **P4. Obstruction Anatomy:** Exhibit the exact line losing an order, needing an extra hypothesis, freezing a controllable freedom or failing on a witness—distinguishing an obstruction to one proof method from general impossibility.
- **P5. Four-Tier Precedent vs. New Ledger (Tier Diagram + Audit Table):**
  - Classify load-bearing ingredients into **Tier 1** (Borrowed Machinery & Precedents), **Tier 2** (Substantive Bridges, Premise Discharge & Analytic Explanations), **Tier 3** (Contributions Without Direct Precedent in Checked Scope), and **Tier 4** (Remaining Open Frontier), leaving uncertain cases explicitly unclassified.
  - **4-Tier Visual Dependency Map (`.svg` or vector `.pdf` in full PDF dossiers):** Map how Tier 1 precedents feed into Tier 2 bridges and Tier 3 advances, bounded by Tier 4 open gaps.
  - **Audit Table:** `Component | Tier | Closest Precedent & Locator | Exact Structural Delta | Local Evidence Locator`.
- **P6. Resolution Map:** Match each verified advance back to P2's pain points, stating updated inferences, remaining assumptions and reusable constructions.
- **P7. Tough Referee Q&A & Primary Source Ledger:** Answer 3–5 sharpest priority/scope objections with exact equation or assumption diffs (conceding partial overlap when warranted). Close with a **Primary Source Ledger** (`Reference | Version / ID | Verified Locator | Role`) and one line recording search date, scope and checked formulations.

## 3. PDF Rendering & Cold Read

Render via [discussion layout](../references/pdf.md) (`render_pdf.py`) or [LaTeX](Letter.md). Use explicit `<!-- page -->` breaks and group wide tables so P3/P5 vector graphics and matrices fit cleanly at final width without clipped text or awkward row splits. Run [delivery](../references/delivery.md) cold-read QA to confirm every claimed difference is directly checkable against the cited primary passage.
