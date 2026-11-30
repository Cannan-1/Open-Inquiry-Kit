# Open Inquiry Kit (v2.1.1)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24684472.svg)](https://doi.org/10.5281/zenodo.24684472)

**DOI:** [10.5281/zenodo.24684472](https://doi.org/10.5281/zenodo.24684472) (Zenodo archive)

**English (Default)** · [中文文档 (README.zh-CN.md)](README.zh-CN.md) · [English User Guide (PDF)](guide/USER_GUIDE.pdf) · [中文使用指南 (PDF)](guide/开放问题研究使用指南.pdf) · [FQH Letter Showcase](showcase/fqh-letter/) · [License (MIT)](LICENSE)

A structured, checkpoint-recoverable autonomous research workflow and skill kit (`$open-inquiry`) designed specifically for **open problems in theoretical physics, mathematics, theoretical computer science (TCS), and small-scale quantitative theory**—where claims have exact definitions, quantifiers, limits, and verifiable analytical proofs, exact certificates, counterexamples, or discriminating finite computations.

---

## Real-World Showcase: Fractional Quantum Hall Letter (Not Peer-Reviewed)

To demonstrate both the real capabilities **and** the honest limits of this framework on a frontier theoretical physics conjecture, the repository includes a complete case study in [`showcase/fqh-letter/`](showcase/fqh-letter/):

> **Title**: *Unbounded Sixth-Order Structure-Factor Coefficient at Fixed Shear in the Laughlin Phase*
> **Problem**: Does the sixth-order guiding-center structure-factor coefficient in the $\nu = 1/3$ Laughlin phase obey the Kumar–Haldane upper bound $s_6 \le 5/144$ once the quartic shear response $s_4 \ge 1/12$ is constrained?

### AI-Assisted Research Disclosure

> **AI-Assisted Research Disclosure.** This manuscript was developed using the *Open Inquiry Kit* workflow with **GPT-6.2 Astra** (at an approximate compute cost of **50% of one \$100 Pro weekly usage quota**). The **final main Letter** ([`main.tex`](showcase/fqh-letter/final-letter/main.tex), [`main.pdf`](showcase/fqh-letter/final-letter/main.pdf)) has been **thoroughly reviewed, verified, and manually rewritten by the author (Hongyi Liu, Westlake University)**. The accompanying **55-page Supplemental Material** ([`supplement.pdf`](showcase/fqh-letter/final-letter/supplement.pdf)) remains **AI-generated and has not yet undergone manual stylistic polishing**. **The author takes full responsibility for all scientific claims, derivations, and conclusions.** **The Letter has not been submitted to any journal and has not undergone peer review; the REVTeX `prl` class option is used purely as a formatting convention.**

### Why We Ship *Both* the Autonomous Baseline and the Final Edition

We deliberately include two snapshots so readers do **not** mistake a single autonomous run for final publication quality:

| Stage | Included Files | What Was Established | What Required Further Human Guidance |
|---|---|---|---|
| **1. Direct Harness + Skills Baseline** ([`baseline-autonomous/`](showcase/fqh-letter/baseline-autonomous/)) | [main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf) (5 pp.) · [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf) (15 pp.) | Direct autonomous execution proved the **isospectral quasi-local counterexample family** (baseline Eq. (2)): fixing **both circular shear weights** at $s_4 = s_4^0 + \epsilon$ ($\epsilon > 0$) with $\Delta s_6 / R^4 \to \epsilon / 24$ and establishing the strain-space $(U, V)$ scaling law, while preserving identical finite-sphere spectra in every symmetry sector and local convergence to the seed. | No universal sixth-order stationarity theorem at $H_1$; no analytic explanation of why repulsive two-body radial shells lower $s_6$; no static positive-semidefinite projected three-body counterexample; exact saturation ($s_4 = 1/12$) open; no disjoint counting-window / aperture readouts, Letter End Matter, or manual rewriting. |
| **2. Human-Guided & Author-Rewritten Final Edition** ([`final-letter/`](showcase/fqh-letter/final-letter/)) | Author-attributed Letter source ([main.tex](showcase/fqh-letter/final-letter/main.tex), [references.bib](showcase/fqh-letter/final-letter/references.bib), `figures/fig1–4.pdf`) · compiled [main.pdf](showcase/fqh-letter/final-letter/main.pdf) (7 pp., incl. End Matter) · 55-p. [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf) (AI-written) | Subsequent human-guided rounds + manual author rewriting of the Letter added five major results: **(1) Universal sixth-order stationarity at** $H_1$ ($\partial_t s_4\vert_0 = \partial_t s_6\vert_0 = 0$, Thm. S9.2); **(2) Repulsive radial pair shells** $A_0(R)$ bending $s_6$ strictly downward ($\sim -I_h R^3/12$, Thm. S12.1), analytically explaining Kumar–Haldane's numerics; **(3) Static positive-semidefinite projected three-body force** crossing $5/144$ at large finite $R$ (Thm. S11.1); **(4) Conditional rigidity at exact saturation** ($s_4 = 1/12$, $w_- = 0$) for rapidly decaying gapped, clustering radial pair parents (Thm. S14.1); **(5) Disjoint counting windows (Sec. S13), soft density-pair aperture readout (Sec. S16)**, verified 38-citation bibliography, and 2-page Letter End Matter. | General many-body exact-saturation rigidity remains explicitly labeled `OPEN`. The 55-page SM remains AI-generated without manual stylistic polishing. |

See [`showcase/fqh-letter/README.md`](showcase/fqh-letter/README.md) for local `latexmk` compilation instructions (note: auxiliary numerical tables and private audit scripts mentioned in the SM are not bundled here and are available from the author upon request).

---

## Scope: Where This Kit Fits (and Does Not)

- **Designed for**:
  - **Theoretical physics**: sharp bounds over model classes, symmetry/sector discrimination, full-observable perturbative checks, thermodynamic-limit bridges, and optional Letter-style manuscript preparation.
  - **Mathematics**: spectral/variational bounds, constructive counterexamples, and bridging exact finite certificates (integer minors, interval enclosures, symbolic identities) to target-class theorems.
  - **Theoretical computer science (TCS) & small-scale quantitative theory**: asymptotic complexity/query/communication bounds, extremal gadget constructions, reduction-hypothesis auditing, and small discriminating calculations.
- **Not tailored out of the box for**: pure software engineering projects, or massive empirical ML benchmark suites (100 GB+ hyperparameter sweeps) without extending statistical ablation rules.

An independent blind transfer validation on a **weighted-ring spectral-gap problem** (separate from the FQH project) is included in [`validation/transfer/report.pdf`](validation/transfer/report.pdf).

---

## Architecture & On-Demand Modules

A single project-local skill (`$open-inquiry`) loads only the module needed for the current phase:

```text
  [Broad direction] ──▶ Mode 0: Scoping (scoping.md) ──▶ Draft problem-card.md
                                                               │
  [Problem card] ──────────────────────────────────────────────▼
                    Mode 1: Start & Checkpoint 1 (state.md + journal.py)
                                        │
           ┌────────────────────────────┴────────────────────────────┐
           ▼                                                         ▼
   Theory & Literature (theory.md)                     Experiments & Certificates (tests.md)
   Quantifiers / Bounded Exploration / Source Map      Pre-registration / Raw Data / 3-Level Evidence
           └────────────────────────────┬────────────────────────────┘
                                        ▼
                            Independent Audit (audit.md)
                     Freeze ──▶ Blind Cold Reconstruction ──▶ Adversarial Pass
                                        │
                                        ▼
                            Delivery & Cold Read (delivery.md)
                        [Optional: Letter Profile profiles/Letter.md]
                  Standalone Deliverable + Repro Command + Verified STATE.md
```

| Module | Source | Role |
|---|---|---|
| **Core Controller** | [SKILL.md](skills/open-inquiry/SKILL.md) | Selects entry mode (scope / start / resume), applies discriminating-action rules at major decisions and resource commitments while permitting bounded free derivation/structure exploration, and enforces strict claim statuses (unclosed proofs stay `OPEN`; `CONDITIONAL` requires a closed proof under explicit extra hypotheses). |
| **Problem Scoping** | [scoping.md](skills/open-inquiry/references/scoping.md) | Converts a broad research direction or paper lead into 2–4 comparable candidate questions and a draft `problem-card.md`. |
| **Theory & Sources** | [theory.md](skills/open-inquiry/references/theory.md) | Formalizes quantifiers and limit orders, maps external theorem hypotheses to local objects, supports bounded structural exploration and degeneracy-breaking probes, and separates exact equality from asymptotic approach. |
| **Experiments & Certificates** | [tests.md](skills/open-inquiry/references/tests.md) | Pre-registers discriminating calculations, preserves all raw and unfavorable outputs, and strictly separates finite measurements, exact finite certificates, and target-class theorems. |
| **Independent Audit** | [audit.md](skills/open-inquiry/references/audit.md) | Freezes candidate proofs and dependencies, runs blind cold reconstruction followed by adversarial step-checking in a fresh context (or discloses `SELF-CHECK` honestly if single-context). |
| **State & Crash Recovery** | [state.md](skills/open-inquiry/references/state.md) + [journal.py](skills/open-inquiry/scripts/journal.py) | Stores immutable SHA-256 checkpoints with atomic index publishing, large-file hash-only indexing, and **`RECOVERY_PENDING_CONFIRMATION`** authorization-rollback protection. |
| **Delivery & Cold Read** | [delivery.md](skills/open-inquiry/references/delivery.md) | Structures readable reports around one question with explicit proof/data locators, column-width visual checks, and standalone cold-read verification. |
| **Optional Letter Profile** | [Letter.md](skills/open-inquiry/profiles/Letter.md) | Loaded only on explicit request: unified narrative arc, concept-before-notation, visible standalone headings, 4 full REVTeX double-column content pages, 4-paragraph Discussion with mechanism comparison, standalone Conclusion, ≥3 vector figures, independent SM, and 5-question PDF-only cold read. |

---

## Verified Runtime Scope vs. Path-Compatible Clients

- **End-to-end verified runtime**: **WSL / Linux + Python 3.10+ + Codex CLI** (verified for native `app-server` `skills/list` discovery, `codex exec` / `codex exec resume` blind audit, cross-context disk recovery, and a **9-second read-only** TUI `/goal` startup/loading check).
- **Important caveat on `/goal`**: The short read-only TUI `/goal` startup check confirms goal creation, skill/card reading, and budget echoing—it is **not** a guarantee of unattended multi-hour long-running execution.
- **Installation-path compatible only (not end-to-end runtime verified)**: Passing `--target .claude/skills` (e.g., for Claude Code) or installing into other `SKILL.md`-compatible agents places the skill cleanly in their project directory, but native discovery, goal commands, and multi-session recovery in those clients have **not** been end-to-end tested here.

---

## Quick Start (3 Steps)

### 1. Install into a New Research Project

From the root of `Open_Inquiry_Kit` (POSIX: WSL / Linux / macOS, Python 3.10+, zero third-party runtime dependencies):

```bash
project_dir="$HOME/research/my-first-inquiry"
mkdir -p "$project_dir"
git -C "$project_dir" init -q

# Install the skill and copy a structured problem-card.md template
python3 install.py "$project_dir" --with-card
```

> **Want a 3-minute smoke test first?** Copy the worked variance demo card instead:
> `python3 install.py "$project_dir" && cp -n examples/problem-card.md "$project_dir/problem-card.md"`
>
> **Path-compatible client install (unverified runtime)**: add `--target .claude/skills`.

### 2. Fill Out `problem-card.md`

Edit `$project_dir/problem-card.md` with your core question, hard conditions, answer criteria, existing materials, budget (with audit/delivery reserve), and deliverable format. See [`examples/problem-card.md`](examples/problem-card.md) or [`examples/problem-card.template.md`](examples/problem-card.template.md).

### 3. Launch Your Agent CLI

```bash
cd "$project_dir"
codex
```

Approve folder access if prompted for a new directory, then send one of the prompts below.

---

## Copy-Paste Prompt Cheat Sheet

| Situation | Prompt |
|---|---|
| **Start from a problem card** | `/goal Use $open-inquiry to investigate and deliver per problem-card.md. Begin execution.` |
| **Start from a broad direction (Mode 0)** | `$open-inquiry I am interested in [topic/paper]. Enter scoping mode: check primary sources, propose 2–4 concrete candidates comparing scientific value, discriminating entry, and budget fit, and draft problem-card.md before running heavy calculations.` |
| **Routine progress check** | `Report only: confirmed conclusions so far, the sharpest open gap, and what the next step will discriminate (or what bounded structure you are exploring). Then continue the goal.` |
| **Amend scope or constraints** | `Authorization update: add [requirement], [keep/replace] prior requirements, keeping the original budget and deadline unchanged. Save the updated authorization to a checkpoint before continuing.` |
| **Resume in a new session** | `$open-inquiry Recover from the latest valid checkpoint. Inspect workspace divergence, new authorizations, live jobs, and remaining original budget before continuing.` |
| **Freeze and deliver** | `Stop expanding scope. Freeze current evidence, proofs, and remaining OPEN obstructions, prepare a readable deliverable with reproduction entry, and save the final checkpoint.` |

*(If a client's `/goal` box does not expand `$open-inquiry`, set `/goal` first and invoke `$open-inquiry Start from problem-card.md` in the next turn.)*

---

## Checkpoint Journal: `verify` Scope & Authorization-Rollback Guard

Normally the agent runs `journal.py` automatically. To audit or recover manually from the project root:

```bash
python3 .agents/skills/open-inquiry/scripts/journal.py --root . status
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect
python3 .agents/skills/open-inquiry/scripts/journal.py --root . restore
```

- **Exact scope of `verify`**: Checks that the highest-numbered checkpoint record has no newer damaged checkpoints ahead of it, matches its canonical JSON SHA-256 and sequence filename, has intact archived bytes for every `inline` evidence entry (and valid digest/size metadata for `hash-only` entries), and matches `.research-journal/STATE.md` byte-for-byte. `verify` does **not** diff live workspace files (use `inspect`), re-walk older historical records below the newest valid checkpoint, verify mathematical truth, or check external API quotas.
- **Authorization-rollback protection (`RECOVERY_PENDING_CONFIRMATION`)**: If the newest checkpoint record or its archived evidence is damaged, `restore` recovers only the older intact checkpoint's **scientific evidence** while **suspending** its archived `authorization`, `budget`, and `next` fields so superseded instructions or stale budgets are never silently reactivated. While pending confirmation, `verify` fails and plain `save` is rejected until live authorization, budget, and next steps are re-confirmed and saved via `save --base <N> --confirm-recovery`.

---

## Repository Map

| What You Need | Entry Point |
|---|---|
| Complete User Guide (English & Chinese) | [English PDF](guide/USER_GUIDE.pdf) · [English MD](guide/USER_GUIDE.md) · [中文 PDF](guide/开放问题研究使用指南.pdf) · [中文 MD](guide/开放问题研究使用指南.md) |
| Real-World FQH Letter Showcase (Baseline + Author-attributed Letter Source/PDFs) | [showcase/fqh-letter/README.md](showcase/fqh-letter/README.md) · [Letter PDF](showcase/fqh-letter/final-letter/main.pdf) · [Final SM PDF](showcase/fqh-letter/final-letter/supplement.pdf) · [Baseline PDF](showcase/fqh-letter/baseline-autonomous/main.pdf) |
| Agent Skill, Profiles, Assets & Scripts | [SKILL.md](skills/open-inquiry/SKILL.md) · [Letter.md](skills/open-inquiry/profiles/Letter.md) · [journal.py](skills/open-inquiry/scripts/journal.py) · [install.py](install.py) |
| Templates & Worked Example | [Variance Demo Card](examples/problem-card.md) · [Blank Template (EN)](examples/problem-card.template.md) · [Blank Template (ZH)](examples/problem-card.template.zh-CN.md) · [draft.json](examples/draft.json) |
| Blind Transfer Validation & Boundaries | [Weighted-Ring Report PDF](validation/transfer/report.pdf) · [VALIDATION.md](VALIDATION.md) · [VALIDATION.zh-CN.md](VALIDATION.zh-CN.md) · [PROTOCOL.md](validation/PROTOCOL.md) |
| Guide Rebuild & Release Notes | [guide/README.md](guide/README.md) · [RELEASE.md](RELEASE.md) |

---

## License & Citation

- **License**: Released under the [MIT License](LICENSE). Note that the public release package excludes private research session logs.
- **Citation**: Use GitHub's **"Cite this repository"** button or see [`CITATION.cff`](CITATION.cff).
- **Integrity Check**: Run `sha256sum -c SHA256SUMS` from the root directory to verify all packaged files.
