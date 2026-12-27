# Changelog

All notable changes to **Open Inquiry Kit** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

---

## [3.3.0] - 2026-12-28

### Added

- **Research memory in both tiers.** Optional `memory_delta` entries preserve selected results, scoped needs, contribution, review pointers and replacement history. Schema 4 records reference immutable snapshots by digest. The original task, claims and receipts keep their existing roles.
- **Cross-route comparison.** `memory`, `obstacles`, `connections` and `strategy` provide four read-only views. They separate scope mismatches, flag a later input for a parked route and compare declared rational thresholds.
- **Review then strengthen.** After a verified campaign round, `audit strengthen` can preview one bounded extension by an accepted critic. New work requires separate evidence and another reviewer.
- **Validation.** Added a power-series example and 20 offline tests for scope, history, recovery, budget and review isolation.

### Changed

- The journal records the signed route and its approval automatically, reuses unchanged memory objects and verifies repeated archive digests once per record read. Each checkpoint retains its full evidence list.
- Both home pages, technical reports and operations guides cover the new workflow. The two field guides and architecture diagrams are synchronized. The showcase index points to the bundled 27 December Letter and Supplemental Material.
- The full entry measures 746 `o200k_base` tokens. Existing checkpoints remain readable without migration.

---

## [3.2.0] - 2026-12-27

### Added

- **Pre-Work Scale Dispatch & User Sign-Off (`inquiry.py route` & `references/dispatch.md`)**:
  - Added a mandatory pre-work pause-and-ask gate resolving whether a new research project runs in **`compact` mode** (single-session / medium-scale default: problem card + checkpoint journal + optional Schema 2 DAG, blocking heavy ceremony in code) or **`campaign` mode** (long-horizon / multi-reviewer work enabling user-selected `focus`, `schema3`, and/or `packets`).
  - `inquiry.py route propose / sign / status` binds `problem-card.md`'s SHA-256 and a separate user-signed approval receipt into `inquiry/route.json`, rejecting automated or placeholder signers (`agent`, `assistant`, `auto`, `self`, `pending`, model names) and invalidating automatically if `problem-card.md` is silently altered.
- **Bilingual Technical Principles Whitepapers (`ARCHITECTURE.md` & `ARCHITECTURE.zh-CN.md`)**:
  - Added comprehensive English and Chinese architectural whitepapers covering the closed-loop scientific research methodology, system design philosophy (author sovereignty, scale dispatch, lazy token mounting, two-layer **dual-track hashing**, and orthogonal state decoupling, illustrated with multi-layer Mermaid flowcharts and state machines), and zero-dependency Python 3.10+ implementation internals.
- **Mainline Selection & Precedent Reduction (`references/mainline.md` & `references/novelty.md`)**:
  - Added structured editorial tests for choosing a paper's central question (alternative openings, the deletion test, and stale-claim sweeps across omitted detours) and stress-testing novelty by attempting a direct derivation from the strongest nearby precedent after aligning notation and limits.
- **Anti-Drift Resume Digest (`continuity.py` / `inquiry.py brief`)**:
  - Read-only session digest separating project, scientific target, audit, final-review, and delivery states; warns when `active_target` stagnates across $\ge 3$ checkpoints while obstacles shift, and schedules candidate routes (`FITS` / `HOLD` and optional expected information value per unit cost) against net research budget.
- **Opt-In Claim Schema 3 & Contract-Bounded Propagation (`routes.py`)**:
  - Supports multiple alternative proof paths per claim, sub-file `<!-- oik:unit -->` block hashing (`shared` context vs. local `units`), six descriptive graph relations, explicit review change classes, and contract-bounded propagation halting cascades at single-path verified consumers with byte-checked `quote` excerpts and `why` reasoning.
- **Opt-In Frozen Two-Way Coverage Audit & Role-Isolated Packets (`review.py`)**:
  - Cross-checks independent file inventories (`inquiry/scope.json`) against `claims.json` in both directions (`unmapped`, `linked_without_independent_basis`, `outside_review`), freezes content-addressed snapshots, partitions load-balanced `builder` / `critic` / leak-free `rebuild` (`blind_inputs`) / `recompute` packets across `--agents N`, enforces non-self objection adjudication, supports single-hop `carry`, and packs verified exports (`release verify` / `release pack`).
- **Expanded Regression Suites (`validation/test_v32.py` & `validation/test_guard.py`)**:
  - Added 20 process-level workflow and dispatch-routing tests, 14 propagation-boundary and Schema 2 lazy-import tests, and the Chinese long-task operations guide (`guide/长任务与复核.md`).

### Changed

- **Token-Efficient Modular Writing & Positioning Specs**:
  - Calibrated `SKILL.md` (~730 tokens) and on-demand leaf specifications (`writing.md`, `Positioning.md`, `Letter.md`, `delivery.md`) to combine strict module roles, 7 anti-defensive prose rules, and mandatory P3/P5 vector route/tier mind-maps + tables with lean mounted token overhead and editorial autonomy.
- **Hardened Review Guard**:
  - `review.py` now enforces `require_review_state()`, blocking `freeze` / `audit` / `release` if a previously checkpointed `inquiry/claims.json` is missing from the live workspace.
- **Updated FQH Showcase to the 2026-12-27 author edition**: `final-letter/` now ships the retitled Letter "Range of the q^6 Coefficient of the Guiding-Center Structure Factor in the Laughlin Phase" (6-page `main.pdf`) together with the expanded 50-page Supplemental Material (`supplement.pdf`), compiled PDFs only; SM page-count wording synced across README / VALIDATION / showcase.

## [3.1.0] - 2026-12-23

### Added

- **Backward Estimation & Partial-Argument Stitching**: Trace hard hypotheses forward to downstream call sites, test whether restricted estimates close the application, combine complementary partial routes, and derive unseen-case predictions before inspection.
- **Journal Schema 4 Target Anchoring**: Separate immutable `target` (`target_anchor`) from the live working lemma `active_target`, requiring inline-archived `--amend-target` notes for any author-approved goal change.
- **Claim Schema 2 & Dual-Track Presentation Hashing**: Verify premise inheritance, conditional premise discharge (`uses.via`), refutation reliance (`negated`), digest-bound `INDEPENDENT` review receipts, and dual-track separation between scientific `evidence` and manuscript `presentation` (`ack-presentation` / `check --delivery`), backed by [`examples/conditional-claim.json`](examples/conditional-claim.json) and 11 contract tests in [`validation/test_v31.py`](validation/test_v31.py).

### Changed

- Streamlined core research references (`discovery.md`, `persistence.md`, `deepening.md`, `theory.md`, `tests.md`) and refreshed both 4-page PDF User Guides (`guide/USER_GUIDE.pdf`, `guide/开放问题研究使用指南.pdf`).

See [RELEASE.md](RELEASE.md) before upgrading a live project.

## [3.0.0] - 2026-12-21

A major architectural release that turns `$open-inquiry` into an end-to-end iterative research, verification, positioning, and publication workflow—expanding beyond theoretical physics into general analytical derivations, algorithm construction, small-scale empirical studies, standalone manuscript revisions, and post-audit literature positioning dossiers.

### Added
- **Iterative Research Loop Modules**:
  - `skills/open-inquiry/references/discovery.md` — structured moves for varying unfixed degrees of freedom, switching representations/duals, transferring tools across fields via stripped-noun abstraction, and turning anomalies into testable predictions.
  - `skills/open-inquiry/references/persistence.md` & `assets/frontier.template.md` — diagnosing the first failed implication at a stall, preserving valid partial results, retiring a broken local method without retiring the target question, and executing structural pivots instead of blind retries.
  - `skills/open-inquiry/references/deepening.md` — value-driven post-result iteration evaluating whether mechanism separation, necessity/rigidity/boundary characterization, or constructive realization significantly raises scientific value within remaining budget.
- **Claim Dependency Graph (`claims.py`)**:
  - Added `skills/open-inquiry/scripts/claims.py` (`affected`, `ack`, `check`), `references/claims.md`, and `assets/claims.template.json` to track interdependent lemmas, proofs, and evidence files as a DAG (`inquiry/claims.json`).
  - Automatically rejects cyclic dependencies, invalid cross-status reliance (e.g., a `PROVED` claim relying on an `OPEN` or `EMPIRICAL_SUPPORT` node), and stale transitive SHA-256 `basis` fingerprints; integrates directly with `journal.py save`.
- **Cross-Platform Checkpoints & Rollback Protection (Schema 3)**:
  - Added native Windows byte-range locking (`msvcrt` on `.writer.lock`) alongside POSIX `flock` + directory `fsync` in `skills/open-inquiry/scripts/journal.py`.
  - Added `.research-journal/HEAD` high-water sequence tracking so complete deletion or corruption of the newest record triggers `RECOVERY_PENDING_CONFIRMATION` and suspends older `authorization`, `budget`, and `next` control fields until explicitly re-confirmed (`--confirm-recovery`).
  - Separated scientific `status`, `audit` (`PENDING`, `SELF_CHECK`, `INDEPENDENT`, `DISPUTED`), and `delivery` (`WORKING`, `DRAFT`, `DELIVERED`) into distinct validated enum fields, requiring `stop_reason` when delivering an unresolved `OPEN` target.
- **Modular Scientific Writing & Anti-Defensive Constraints**:
  - Added `skills/open-inquiry/references/writing.md` defining strict section module contracts (Modules A–I: Title, Abstract, Introduction, Setup & Notation, Results & Proof Narrative, Figures & Tables, Discussion, Conclusion, Main-Text vs. Appendix/SM Partition), a Genre-to-Module Matrix, 7 hard constraints against LLM defensive writing and AI-slop tics, paragraph-level 3-slot micro-architecture, and a 4-pass revision pipeline.
- **Three Delivery & Publishing Options (A / B / C)**:
  - **Option A — Discussion-Paper / Report PDF**: Bundled `scripts/render_pdf.py`, `scripts/discussion.cjs`, `assets/discussion.css`, and `references/pdf.md` for local single-column UTF-8 Markdown → PDF publishing with KaTeX math, overflow/collision verification, embedded fonts, footers, and bookmarks.
  - **Option B — Journal / arXiv LaTeX & Letter Profile**: Upgraded `profiles/Letter.md` with Page-1 entry discipline, visible section navigation, column-width figure QA, citation-role auditing, independently readable Supplemental Material with a Claim-to-Proof Index, and clean isolated build checks.
  - **Option C — Literature Positioning, Precedent & Novelty Dossier PDF**: Added `profiles/Positioning.md` for post-audit deep positioning (standalone or paired with A/B), including a 3-gate adversarial novelty stress-test, 7 dossier modules (P1–P7), visual SVG mind-maps + structured tables for **P3** (Prior-Art Landscape & Exact Stopping Lines) and **P5** (4-tier Precedent-vs-New Contribution Ledger), pain-point resolution mapping, tough referee Q&A, and a Primary Source Ledger.
- **Updated FQH Showcase (`showcase/fqh-letter/final-letter/`)**:
  - Replaced the earlier v2.1.1 draft and unpolished 55-page AI SM with the **author-rewritten revised edition (2026-12-21)**—including **both** the 6-page main Letter (`main.pdf`) and the 50-page Supplemental Material (`supplement.pdf`) as compiled PDFs, adding the Gaussian-screened Coulomb potential exclusion and full author responsibility across both manuscripts. The author's self-written revised LaTeX sources are not redistributed; only the compiled PDFs and the Stage 1 autonomous-baseline PDFs are bundled.
  - Clearly labeled `showcase/fqh-letter/baseline-autonomous/` as the historical autonomous baseline produced with **Open Inquiry Kit v2.1.1**.
- **Guides, Localization & Automated Tests**:
  - Added `--lang zh` to `install.py` and bundled `assets/problem-card.template.zh-CN.md`.
  - Added worked Chinese research article `guide/写作示例.md` / `guide/写作示例.pdf` and deterministic plot generator `guide/figure.py`.
  - Added `validation/test_v3.py` (12 regression tests), `validation/check_release.py` (end-to-end release & numerical verifier), and 5 archived workflow snapshots under `validation/v3/`.

### Changed
- Streamlined `skills/open-inquiry/SKILL.md` (77 → 46 lines) and rewrote core references (`scoping.md`, `theory.md`, `tests.md`, `audit.md`, `state.md`, `delivery.md`) into tighter, higher-signal instructions.
- Added lightweight standalone entry paths for manuscript revision and Option C literature positioning without requiring project journal initialization.
- Corrected symbol collisions and pagination in the self-written FQH PDFs: screening length unified to $\xi_{\rm sc}$ in main Eq. (11), contact-parent coefficient unified to $h_1 H_1$ in SM Table S1 / Theorem S14.1, and SM references repaginated (50 pp.) so [1] Haldane (1983) is no longer an orphan line.
- Cleaned `validation/transfer/interruption/pre-reader/`: its `SHA256SUMS` now lists only the five redistributed report-subset files, and `figure.py` / `README.md` reference the preserved evidence one level up in `validation/transfer/` (byte-identical inputs), removing stale manifest entries for files never shipped in this directory.
- Upgraded `tests.md` to separate **Explore**, **Discriminate**, and **Confirm** modes and clarified universal vs. existential refutation criteria.
- Connected `audit.md` directly to adversarial novelty and priority stress-testing (`profiles/Positioning.md`).
- Rebuilt English and Chinese User Guides (`guide/USER_GUIDE.pdf`, `guide/开放问题研究使用指南.pdf`) into crisp 4-page editions using the shared discussion-paper renderer (`guide/build.py`).
- Hardened `install.py` with target-path/symlink checks and side-effect-free `--diff` inspection.

### Removed
- Removed legacy XeLaTeX guide layout files (`guide/source/layout.tex`, `guide/source/layout-en.tex`) in favor of the unified local Markdown-to-PDF renderer.
- Removed defensive disclaimer boilerplate from top-level documentation and validation pages.

### Migration from v2.1.1
1. Inspect local skill customizations with `python3 install.py ../my-inquiry --diff`, back up any custom edits, and upgrade with `python3 install.py ../my-inquiry --upgrade`.
2. Existing `problem-card.md` files and `.research-journal/` histories are preserved and remain readable.
3. New checkpoints write schema 3 records requiring exact single-label `status`, `audit`, and `delivery` fields (move any prose commentary out of `status` before saving). Avoid alternating v2.x and v3.0 writers on the same journal.

---

## [2.1.1] - 2026-11-30

Final polish on top of v2.1.0 for GitHub and Zenodo distribution:
- Added author attribution (**Hongyi Liu**, School of Science, Westlake University) and an explicit **AI-Assisted Research Disclosure** to `showcase/fqh-letter/final-letter/main.tex` and recompiled the 7-page `main.pdf` alongside the 55-page `supplement.pdf`.
- Aligned Data Availability statements and Stage 1 vs. Stage 2 comparison tables across `README.md`, `README.zh-CN.md`, `VALIDATION.md`, `VALIDATION.zh-CN.md`, and `showcase/fqh-letter/README.md`.
- Updated the Chinese guide template pointer to `examples/problem-card.template.zh-CN.md`.

---

## [2.1.0] - 2026-11-29

International English-first GitHub & Zenodo public release:
- Rewrote core documentation and templates in English with synchronized Chinese counterparts (`README.zh-CN.md`, `VALIDATION.zh-CN.md`, `guide/开放问题研究使用指南.pdf`).
- Bundled the real-world fractional quantum Hall Letter case study (`showcase/fqh-letter/`) showing both the autonomous baseline (`baseline-autonomous/`) and the human-guided, author-rewritten final edition (`final-letter/`).
- Added MIT `LICENSE`, `CITATION.cff`, and preserved subdirectory `validation/transfer/SHA256SUMS` manifests.

---

## [2.0.1] - 2026-11-27

Targeted hardening release on top of v2.0.0:
- Added `RECOVERY_PENDING_CONFIRMATION` authorization-rollback protection to `journal.py` and dual fault-injection tests in `validation/test_recovery.py`.
- Scoped the discriminating-action rule to major research forks while allowing bounded free structural exploration; strictly separated `OPEN` from `CONDITIONAL`.
- Added the optional `profiles/Letter.md` publication profile.
