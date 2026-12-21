# Open Inquiry Kit (v3.0.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24684471.svg)](https://doi.org/10.5281/zenodo.24684471)

**English (Default)** · [中文文档](README.zh-CN.md) · [User Guide (PDF)](guide/USER_GUIDE.pdf) · [中文指南 (PDF)](guide/开放问题研究使用指南.pdf) · [FQH Letter Showcase](showcase/fqh-letter/) · [Validation](VALIDATION.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)

**A project-local autonomous research workflow, claim-governance toolkit, and modular scientific publishing skill (`$open-inquiry`)**—designed for analytical derivations, mathematical/algorithmic constructions, theoretical physics, small-scale empirical studies, adversarial novelty positioning, and publication-ready manuscript writing.

Research methods adapt to the problem; the author keeps full control over the original question, hard constraints, budget, and publication decisions.

---

## Core Research Workflow

```mermaid
flowchart TD
    A["Original Scientific Question"] --> B["Structural Exploration & Discrimination"]
    B --> C["Substantive Result"]
    C --> D["Verify Proof, Evidence & Scope"]
    D --> E{"Does a Next Step Significantly Raise Scientific Value?"}
    E -->|Yes, within budget| F["Mechanism, Rigidity, Classification or Realization"]
    F --> B
    E -->|No, or reserve reached| G["Final Audit & Delivery (Options A / B / C)"]
```

1. **Frame & Explore (`A → B`)**: Lock the exact quantifiers, hard conditions, and budget in `problem-card.md`, then vary unfixed degrees of freedom, switch representations, transfer cross-field tools, and run discriminating checks. When a route stalls, diagnose the first failed implication and pivot structurally rather than repeating blind trials.
2. **Verify & Track (`C → D`)**: Audit load-bearing steps via cold reconstruction and adversarial challenge, track interdependent lemmas and evidence files in `inquiry/claims.json`, and persist state in SHA-256 atomic checkpoints.
3. **Deepen Selectively (`D → E → F → B`)**: Once a credible answer is secured and saved, evaluate whether uncovering the underlying mechanism, proving rigidity/boundary necessity, establishing a sharp classification, or constructing a physical/algorithmic realization significantly elevates scientific value within the remaining budget.
4. **Audit & Deliver (`E → G`)**: At the delivery reserve or agreed stopping point, produce a standalone, human-readable deliverable through **Option A** (discussion-paper PDF), **Option B** (journal/arXiv LaTeX & Letter + SM), or **Option C** (post-audit Literature Positioning, Precedent & Novelty Dossier PDF).

---

## What's New in v3.0.0

- **Full Iterative Research Loop**: Added dedicated modules for [autonomous discovery](skills/open-inquiry/references/discovery.md), [structured persistence through obstructions](skills/open-inquiry/references/persistence.md), and [in-scope result deepening](skills/open-inquiry/references/deepening.md), alongside Explore / Discriminate / Confirm testing tiers.
- **DAG Claim Tracking & Schema 3 State**: Added [`claims.py`](skills/open-inquiry/scripts/claims.py) (`affected`, `ack`, `check`) for transitive dependency and staleness detection, plus separated enum validation for `status`, `audit`, and `delivery` (allowing clean `DELIVERED` handoffs for sharply bounded `OPEN` targets with `stop_reason`).
- **Native Windows + POSIX Journal & Rollback Guard**: Cross-platform locking (`msvcrt` on Windows, `flock` + `fsync` on POSIX) and `.research-journal/HEAD` high-water tracking that detects missing or damaged newer records and suspends stale authorization until confirmed.
- **Modular Writing & Anti-Defensive Rules**: Rebuilt [`writing.md`](skills/open-inquiry/references/writing.md) with strict module contracts (Modules A–I), seven hard constraints eliminating LLM defensive hedging and AI-slop phrasing, paragraph-level micro-architecture, and a 4-pass revision pipeline.
- **Three Delivery Options (A / B / C)**: Added a built-in Markdown-to-PDF renderer (**Option A**), upgraded the journal/arXiv LaTeX & Letter profile (**Option B**), and introduced **Option C** ([`profiles/Positioning.md`](skills/open-inquiry/profiles/Positioning.md)) for post-audit literature positioning, visual prior-art/novelty mind-maps, 4-tier Precedent-vs-New tables, and referee Q&A.

See [CHANGELOG.md](CHANGELOG.md) for the complete version history and migration notes.

---

## Quick Start

Run from the extracted kit root. The installer, checkpoint journal, and claim tracker require only **Python 3.10+ (standard library, Windows and POSIX)**. On Windows, replace `python3` with `python` as needed.

```bash
# Install the skill and create a starter problem card (--lang zh for Chinese)
python3 install.py ../my-inquiry --with-card
```

This installs [`open-inquiry`](skills/open-inquiry/SKILL.md) into `.agents/skills/open-inquiry/` (use `--target .claude/skills` for another project-relative skills path) while keeping case studies and validation suites cleanly out of your workspace.

Edit [`problem-card.md`](examples/problem-card.template.md) with your question, hard conditions, success criteria, budget, and target audience—or try the bundled [variance exercise](examples/problem-card.md). Open the project in your agent client and choose an entry prompt:

| Scenario | Prompt |
|---|---|
| **Start an inquiry** | `Use $open-inquiry to investigate problem-card.md. Keep the original target and hard constraints fixed. Explore competing mechanisms, test promising ideas, pivot substantively at the first serious obstruction, and deepen within budget if a further step raises scientific value. Reserve budget for audit and delivery.` |
| **Resume a project** | `Use $open-inquiry to verify the journal, workspace changes, live jobs, and remaining budget. Continue from the last established result and state what new evidence would reopen any parked route.` |
| **Revise manuscript only** | `Use $open-inquiry to revise the abstract, introduction, discussion, and conclusion of the supplied manuscript for a specialist who has never seen our notes. Follow the modular writing workflow, remove defensive hedges, keep load-bearing conditions and evidence locators, and return the revised text directly.` |
| **Option C positioning dossier** | `Use $open-inquiry with Option C (profiles/Positioning.md). Run an adversarial novelty and priority review against verified primary literature, then deliver a standalone PDF dossier covering problem genealogy, prior-art route map & matrix, why earlier routes stalled, a 4-tier Precedent-vs-New visual map & audit table, pain points resolved, and tough referee Q&A.` |

Standalone manuscript revisions and Option C positioning audits require no new research journal.

---

## Architecture & On-Demand Modules

A single skill (`$open-inquiry`) loads only the modules needed for the current step:

| Workflow Stage | Module | Role |
|---|---|---|
| **Controller** | [SKILL.md](skills/open-inquiry/SKILL.md) | Routes scoping, active research, continuation, standalone review/editing, and Option A/B/C delivery; enforces verdict labels |
| **Scoping** | [scoping.md](skills/open-inquiry/references/scoping.md) | Converts broad directions or paper leads into testable questions and a `problem-card.md` |
| **Discovery** | [discovery.md](skills/open-inquiry/references/discovery.md) | Varies free degrees of freedom, switches representations, transfers cross-field tools, and derives separating predictions |
| **Theory & Tests** | [theory.md](skills/open-inquiry/references/theory.md) · [tests.md](skills/open-inquiry/references/tests.md) | Pins down quantifiers, limit orders, and source assumption maps; separates Explore / Discriminate / Confirm evidence |
| **Persistence** | [persistence.md](skills/open-inquiry/references/persistence.md) | Diagnoses the first failed implication, preserves valid partial results, and executes structural pivots |
| **Deepening** | [deepening.md](skills/open-inquiry/references/deepening.md) | Evaluates high-value post-result moves (mechanism, rigidity, classification, boundary necessity, realization) within budget |
| **Audit** | [audit.md](skills/open-inquiry/references/audit.md) | Cold reconstruction + adversarial step critique, bridging into adversarial novelty/priority review |
| **Claims & State** | [claims.md](skills/open-inquiry/references/claims.md) · [state.md](skills/open-inquiry/references/state.md) | DAG dependency verification (`claims.py`) + SHA-256 atomic checkpoints with rollback protection (`journal.py`) |
| **Writing & QA** | [writing.md](skills/open-inquiry/references/writing.md) · [delivery.md](skills/open-inquiry/references/delivery.md) | Module A–I prose contracts, 7 anti-defensive rules, 4-pass revision pipeline, visual QA, and 5-question cold read |

---

## Three Publishing & Delivery Options (A / B / C)

Deliver standalone or combine a main manuscript (A or B) with a companion positioning dossier (C):

| Option | Profile / Guide | Output & Strengths |
|---|---|---|
| **Option A — Discussion Paper / Report PDF** | [pdf.md](skills/open-inquiry/references/pdf.md) · [`render_pdf.py`](skills/open-inquiry/scripts/render_pdf.py) | Single-column UTF-8 Markdown → PDF with KaTeX math, automatic overflow & equation-number checks, embedded fonts, footers, and bookmarks. Optional typesetting setup in [guide/README.md](guide/README.md); worked Chinese research example in [guide/写作示例.pdf](guide/写作示例.pdf). |
| **Option B — Journal / arXiv LaTeX & Letter** | [profiles/Letter.md](skills/open-inquiry/profiles/Letter.md) | Publication-grade LaTeX/REVTeX layout: Page-1 narrative accessibility, visible section hierarchy, 4-paragraph Discussion, column-width vector figure QA, citation-role audit, independently readable Supplemental Material with Claim-to-Proof Index, and clean isolated rebuilds. |
| **Option C — Literature Positioning & Novelty Dossier PDF** | [profiles/Positioning.md](skills/open-inquiry/profiles/Positioning.md) | Post-audit deep-dive PDF (Modules P1–P7): problem genealogy & pain-point origin, **P3** Prior-Art Route Mind-Map (`.svg`) + Matrix with exact stopping lines, obstruction anatomy (why earlier routes stalled), **P5** 4-tier Precedent-vs-New Visual Map (`.svg`) + Audit Table, pain-point resolution map, tough referee Q&A, and Primary Source Ledger. |

---

## Real-World Showcase & Case Studies

### 1. Frontier Theoretical Physics Letter ([`showcase/fqh-letter/`](showcase/fqh-letter/README.md))

A real-world study of the $\nu = 1/3$ Laughlin fractional quantum Hall sixth-order structure-factor conjecture ($s_6 \le 5/144$ at fixed quartic shear $s_4 \ge 1/12$), archiving both the **Open Inquiry Kit v2.1.1 autonomous baseline** and the **author-rewritten revised Letter and Supplemental Material (2026-12-15)**:

> **AI Use Disclosure.** GPT-6.2 Astra assisted with an early draft in the *Open Inquiry Kit* **v2.1.1** workflow (documented on [Zenodo: 10.5281/zenodo.24684472](https://doi.org/10.5281/zenodo.24684472)). The author (**Hongyi Liu**, School of Science, Westlake University) **completely rewrote both the revised main Letter ([`main.pdf`](showcase/fqh-letter/final-letter/main.pdf), 6 pp.) and the revised Supplemental Material ([`supplement.pdf`](showcase/fqh-letter/final-letter/supplement.pdf), 30 pp.)**, added the Gaussian-screened Coulomb potential exclusion, revised all proofs and figures, and independently verified all algebraic and finite-sphere calculations, taking full responsibility for all scientific content. GPT-6.2 Sol and Gemini 4 Neon assisted with review, editing, and revisions to the verification and plotting scripts. The manuscript is not peer-reviewed; REVTeX `prb` is used strictly as a formatting convention.

| Stage | Packaged Artifacts | Key Scientific Results |
|---|---|---|
| **Stage 1: v2.1.1 Autonomous Baseline** | [baseline main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf) (5 pp.) · [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf) (15 pp.) | Direct autonomous output of **Open Inquiry Kit v2.1.1** (`GPT-6.2 Astra`): proved the isospectral quasi-local counterexample family fixing both circular shear weights ($s_4 = s_4^0 + \epsilon$, $\Delta s_6 / R^4 \to \epsilon/24$) and strain-space $(U, V)$ scaling while preserving identical finite-sphere spectra. |
| **Stage 2: Author-Rewritten Revised Letter & Supplement (2026-12-15)** | Full compilable LaTeX for **both** main text and SM ([main.tex](showcase/fqh-letter/final-letter/main.tex), [supplement.tex](showcase/fqh-letter/final-letter/supplement.tex), 16 `sections/*.tex`, 10 vector figures) · [main.pdf](showcase/fqh-letter/final-letter/main.pdf) (6 pp.) · [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf) (30 pp.) | **Both Letter and Supplemental Material fully rewritten and independently verified by the author**: fixed-shear isospectral family (Secs. S1–S7), universal sixth-order linear stationarity at $H_1$ (Secs. S8–S9), opposite static curvatures for positive three-body $V_R$ vs. repulsive annular pair source $A_0(R)$ explaining prior numerics (Secs. S10–S12), exact-saturation radial-pair rigidity plus the new **Gaussian-screened Coulomb exclusion** $s_4 > 1/12$ (Sec. S14), real-space counting windows (Sec. S13), finite-sphere chord/geodesic checks (Sec. S15), and density-pair aperture probes (Sec. S16). |

### 2. Independent Transfer & Workflow Validation

- **Weighted-Ring Spectral-Gap Study ([`validation/transfer/`](validation/transfer/README.md))**: Multi-session proof with checkpoint recovery across an `UPDATE.md` amendment, figure scripts, and compiled 2-page report ([report.pdf](validation/transfer/report.pdf)).
- **v3 Workflow Cases ([`validation/v3/`](validation/v3/README.md))**: Five archived scenarios exercising constructive proof, incomplete-record refutation, universal impossibility with deepening, bounded `OPEN` delivery, and journal-free manuscript editing.

---

## Upgrading, Checkpoints & Reproducible Checks

```bash
# Inspect differences and upgrade an existing project atomically (keeps card & journal intact)
python3 install.py ../my-inquiry --diff
python3 install.py ../my-inquiry --upgrade

# Check project checkpoints and claim graph from the project root
python3 .agents/skills/open-inquiry/scripts/journal.py --root . status
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect
python3 .agents/skills/open-inquiry/scripts/claims.py --root . check
```

Verify the full kit archive, tests, and PDF builds from the kit root (see [VALIDATION.md](VALIDATION.md)):

```bash
python3 validation/check_release.py
python3 validation/test_recovery.py
python3 validation/test_v3.py
python3 guide/build.py --check   # optional: requires PDF publishing environment
```

---

## Citation & License

Released under the [MIT License](LICENSE). See [`CITATION.cff`](CITATION.cff) or cite as:

```bibtex
@software{liu2026openinquirykit,
  author       = {Liu, Hongyi},
  title        = {Open Inquiry Kit: Autonomous Research, Evidence Review and Scientific Writing},
  version      = {3.0.0},
  year         = {2026},
  month        = dec,
  affiliation  = {Westlake University},
  license      = {MIT},
  url          = {https://github.com/Cannan-1/Open-Inquiry-Kit}
}
```
