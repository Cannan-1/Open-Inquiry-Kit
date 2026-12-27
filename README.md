# Open Inquiry Kit (v3.3.0)

**English (Default)** · [中文主页](README.zh-CN.md) · **[Technical Report](ARCHITECTURE.md)** · [User Guide (PDF)](guide/USER_GUIDE.pdf) · [中文指南 (PDF)](guide/开放问题研究使用指南.pdf) · [Operations & Upgrade](RELEASE.md) · [FQH Showcase](showcase/fqh-letter/README.md) · [Validation](VALIDATION.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)

`$open-inquiry` is a project-local workflow and academic publishing skill for open scientific problems—built for analytical proofs, mathematical and algorithmic constructions, theoretical physics, small-scale empirical studies, precedent-based novelty reviews, and manuscript writing.

Methods adapt freely to the problem; the author retains control over the original question, hard constraints, workflow scale routing, budget ceiling, and publication decisions. For research memory, dual-track hashing, and local state transitions, see the [Technical Report](ARCHITECTURE.md).

---

## Core Research Loop

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 11, 'nodeSpacing': 16, 'rankSpacing': 26, 'wrappingWidth': 185}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    A(["Original Scientific Question"]):::auth --> B["Explore & Discriminate"]:::agent
    B --> C["Check Evidence & Scope"]:::kern
    C --> D["Select Results & Gaps"]:::kern
    D --> E{{"What Changes Downstream?"}}:::gate
    E -->|"New input"| F["Revisit a Paused Route"]:::agent
    E -->|"Same obstacle"| H["Test Another Representation"]:::agent
    F --> I{{"Further Work Authorized & Useful?"}}:::gate
    H --> I
    E -->|"Target met or stop"| G(["Final Audit & Delivery"]):::ok
    I -->|"Yes"| B
    I -->|"No"| G
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

1. **Frame & Explore**: Lock exact quantifiers, limit orders, and hard constraints in `problem-card.md`, then explore free degrees of freedom, dual representations, and cross-field tool transfers. When a lemma stalls, locate the first broken implication and work backward from downstream uses to test whether a weaker estimate already closes the application.
2. **Verify with Dual-Track Hashing**: Audit load-bearing steps via cold reconstruction and separate scientific proof digests from manuscript prose digests—polishing wording never invalidates proved theorems, while changing a proof automatically blocks stale prose handoffs.
3. **Deepen by Scientific Value**: Once an answer is banked, evaluate whether uncovering mechanism, boundary rigidity, complete classification, or physical/algorithmic realization justifies further budget, storing extensions as separate child claims.
3. **Select & Deepen**. Substitute the new result at the first failed step. Test a reopened route or a weaker hypothesis first. If successive improvements leave the same gap, work backward from the application to the weakest estimate it needs.

---

## Quick Start

Run the installer from the extracted kit root using **Python 3.10+ (standard library only, native Windows and POSIX, completely offline)**. Use `python` in place of `python3` on Windows if needed.

```bash
python3 install.py ../my-inquiry --with-card
```

This installs [`open-inquiry`](skills/open-inquiry/SKILL.md) into `../my-inquiry/.agents/skills/open-inquiry/` (pass `--lang zh` for a Chinese card or `--target .claude/skills` for another project-relative path) while leaving showcases and test suites out of your workspace. Fill in `../my-inquiry/problem-card.md` (or try the [variance exercise](examples/problem-card.md)) and send a prompt:

| Goal | Starting Prompt |
|---|---|
| **Pursue a problem** | `Use $open-inquiry to investigate problem-card.md. First ask me to choose and sign off on a compact or campaign route. Keep the original target and hard conditions fixed, work back from downstream uses if a lemma stalls, and reserve budget for verification and delivery.` |
| **Find a question** | `Use $open-inquiry to propose one sharp question from these observations. Identify an unseen case where rival mechanisms predict opposite outcomes, and stop with the proposal.` |
| **Resume across sessions** | `Use $open-inquiry to check the signed route and checkpoint brief, inspect live file changes and remaining budget, and continue from the last verified step.` |
| **Edit prose only (no journal)** | `Use $open-inquiry to revise the abstract, introduction, discussion, and conclusion of this manuscript in my voice. Remove defensive hedges, keep load-bearing conditions and evidence locators, and return the revised text directly.` |
| **Positioning dossier (no journal)** | `Use $open-inquiry with Option C (profiles/Positioning.md). Try deriving our claim from the closest precedent first, then deliver a standalone PDF dossier with problem genealogy, P3 route mind-map & stopping-line matrix, obstruction anatomy, and P5 4-tier Precedent-vs-New diagram & ledger.` |

---

## Project Scale Routing & On-Demand Loading

To avoid heavyweight review overhead on short or medium tasks, `$open-inquiry` pauses before substantial work on a new project to ask the user to confirm and sign a scale tier in `inquiry/route.json` (placeholder agent signatures are rejected in code):

- **`compact` Lightweight Mode (Default)**: Uses `problem-card.md`, atomic checkpoints, and optional Schema 2 dependency checks; Schema 3 quote receipts and multi-agent review packets are disabled in code.
- **`campaign` Long-Horizon Mode (Opt-In)**: For multi-session open problems, long supplements, or multi-reviewer audits, enables the user-selected subset of anti-drift focus notes (`focus.json`), contract-bounded proof graphs (Schema 3), and blind review packets (`scope.json`).
- **Journal-Free Track**: Targeted prose edits, standalone reviews, and standalone Option C positioning dossiers load their leaf modules directly without initializing a journal or route.

The full [`SKILL.md`](skills/open-inquiry/SKILL.md) entry measures **746 tokens** under `o200k_base`. The 20 topical references and two publishing profiles load on demand.

## Research Memory Across Sessions

An estimate derived to control a remainder may also settle convergence of a series on a different route. To recover that connection later, record the precise estimate the stalled argument needs.

In either `compact` or `campaign`, include a small [`memory_delta`](skills/open-inquiry/assets/memory.example.json) in the checkpoint draft when a finding changes the next decision. Save as usual between decisions. Start with `inquiry.py brief`, then inspect only the relevant view.

| Command | What it shows |
|---|---|
| `inquiry.py memory` | Selected statements, premises, proof locations and review pointers |
| `inquiry.py obstacles` | Distinct routes waiting on the same input |
| `inquiry.py connections` | Possible links to paused routes and differences in scope |
| `inquiry.py strategy` | Threshold changes and repeated local refinements worth reconsidering |

All four views are read-only. Check each proposed link in the original proof. The target and review status remain independent. A `campaign` with `packets` can also preview a [post-review extension](RELEASE.md) after the round passes. Each new derivation requires separate review. See the [Technical Report](ARCHITECTURE.md) and [Operations Guide](RELEASE.md).

---

## Delivery Options (Option A / B / C)

Deliver standalone or pair a main paper (A or B) with a companion positioning dossier (C) (typesetting setup in [`guide/README.md`](guide/README.md)):

| Option | Profile | Deliverable & Key Strengths |
|---|---|---|
| **Option A — Discussion Paper / Report PDF** | [pdf.md](skills/open-inquiry/references/pdf.md) | Offline single-column Markdown → PDF with KaTeX math, automatic page-overflow and equation-number collision checks, embedded font verification, and bookmarks. Worked example: [`guide/写作示例.pdf`](guide/写作示例.pdf). |
| **Option B — Journal Letter / arXiv LaTeX** | [profiles/Letter.md](skills/open-inquiry/profiles/Letter.md) | Page-1 narrative entry, mainline deletion test, column-width vector figure QA, citation-role checks, and an independently readable Supplemental Material opening with a **Claim-to-Proof Index**. |
| **Option C — Literature Positioning Dossier PDF** | [profiles/Positioning.md](skills/open-inquiry/profiles/Positioning.md) | Seven-module post-audit dossier (P1–P7): problem genealogy, **P3** vector Prior-Art Route Mind-Map + Stopping-Line Matrix, obstruction anatomy, **P5** 4-Tier Precedent-vs-New Map + Ledger, and tough referee Q&A. |

---

## Real-World Showcase: Fractional Quantum Hall Letter ([`showcase/fqh-letter/`](showcase/fqh-letter/README.md))

A study of the $\nu = 1/3$ Laughlin fractional quantum Hall sixth-order structure-factor conjecture ($s_6 \le 5/144$ at constrained quartic shear $s_4 \ge 1/12$), archiving both the **v2.1.1 autonomous baseline** and the **author-rewritten revised edition (2026-12-27)**:

> **AI Use & Authorship Disclosure.** GPT-6.2 Astra assisted with an early draft in the *Open Inquiry Kit* **v2.1.1** workflow ([Zenodo: 10.5281/zenodo.24684472](https://doi.org/10.5281/zenodo.24684472)). **Hongyi Liu** (School of Science, Westlake University) **completely rewrote both the 6-page Letter ([`main.pdf`](showcase/fqh-letter/final-letter/main.pdf)) and the 50-page Supplemental Material ([`supplement.pdf`](showcase/fqh-letter/final-letter/supplement.pdf))**, added the Gaussian-screened Coulomb exclusion theorem, revised all proofs and figures, independently verified all algebraic and finite-sphere calculations, and takes full responsibility for all scientific content. The Letter credits GPT-6.2 Astra, GPT-6.2 Sol, Gemini 4 Neon, GPT-6.3 Astra and OpenAI Codex for assistance with drafting, proof review, figures and verification code. The manuscript has not been peer reviewed; the revised edition is redistributed as compiled PDFs only.

| Stage | Bundled PDFs | Key Scientific Results |
|---|---|---|
| **Stage 1: v2.1.1 Autonomous Baseline** | [baseline main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf) (5 pp.) · [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf) (15 pp.) | Direct autonomous output of **v2.1.1** (`GPT-6.2 Astra`): proved the isospectral quasi-local counterexample family fixing both circular shear weights ($s_4 = s_4^0 + \epsilon$, $\Delta s_6/R^4 \to \epsilon/24$) and strain-space $(U,V)$ scaling while preserving finite-sphere spectra across all sectors. |
| **Stage 2: Author-Rewritten Revised Edition (2026-12-27)** | [final main.pdf](showcase/fqh-letter/final-letter/main.pdf) (6 pp.) · [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf) (50 pp.) | At every sufficiently small fixed $\epsilon=s_4-1/12>0$, the manuscript reports that smooth radial pair repulsions realize every real $s_6$ when range and strength may depend on the targets (Theorem S12.1, Secs. S12–S17). For rapidly decaying radial pseudopotentials at exact saturation, the rigidity result assumes (A1)–(A4) (Theorem S18.1). |

---

## Upgrading & Automated Verification

Inspect local skill customizations with `--diff` and back them up before running `--upgrade` (`problem-card.md`, `.research-journal/`, and research files stay untouched; see [RELEASE.md](RELEASE.md)):

```bash
python3 install.py ../my-inquiry --diff
python3 install.py ../my-inquiry --upgrade
```

Run all **seven offline test suites** from the kit root (see [VALIDATION.md](VALIDATION.md)):

```bash
python3 validation/check_release.py
python3 validation/test_recovery.py
python3 validation/test_v3.py
python3 validation/test_v31.py
python3 validation/test_v32.py
python3 validation/test_v33.py
python3 validation/test_guard.py
python3 guide/build.py --check   # optional: requires local PDF publishing stack
```

---

## Citation & License

Released under the [MIT License](LICENSE). Permanent project DOI: [10.5281/zenodo.24684471](https://doi.org/10.5281/zenodo.24684471). See [`CITATION.cff`](CITATION.cff) or cite as:

```bibtex
@software{liu2026openinquirykit,
  author       = {Liu, Hongyi},
  title        = {Open Inquiry Kit: Autonomous Research, Evidence Review and Scientific Writing},
  version      = {3.3.0},
  year         = {2026},
  month        = dec,
  affiliation  = {Westlake University},
  license      = {MIT},
  doi          = {10.5281/zenodo.24684471},
  url          = {https://github.com/Cannan-1/Open-Inquiry-Kit}
}
```
