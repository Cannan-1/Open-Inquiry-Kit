# Release Notes

## Open Inquiry Kit v3.0.0 (2026-12-21)

A major architectural upgrade focused on discovering productive questions, breaking through technical obstructions, tracking interdependent claims, and turning verified results into publication-ready prose.

- **Modular Inquiry Loop.** Refined the controller (`SKILL.md`) to route scoping, active research, continuation, scientific review, and standalone writing-only revisions (no journal setup required for one-off edits). Added dedicated modules for [autonomous discovery](skills/open-inquiry/references/discovery.md), [structured persistence through obstructions](skills/open-inquiry/references/persistence.md), and [in-scope result deepening](skills/open-inquiry/references/deepening.md).
- **Evidence & Verdict Separation.** Separated exploration, discrimination, and confirmation in [tests.md](skills/open-inquiry/references/tests.md). Enforced distinct enum fields for scientific `status`, `audit`, and `delivery` in schema 3 checkpoints, with mandatory `stop_reason` when delivering an unresolved `OPEN` target cleanly.
- **Claim Dependency Tracking.** Added optional DAG tracking (`inquiry/claims.json`) and [`claims.py`](skills/open-inquiry/scripts/claims.py) (`affected`, `ack`, `check`) to trace downstream impact, block invalid cross-status dependencies, and detect stale transitive evidence. Integrated directly with `journal.py save`.
- **Cross-Platform Journal & Rollback Protection.** Added native Windows byte-range locking (`msvcrt`) alongside POSIX `flock`. Introduced `.research-journal/HEAD` high-water tracking so missing or damaged newer records trigger `RECOVERY_PENDING_CONFIRMATION` and suspend superseded authority until explicitly re-confirmed.
- **Modular Scientific Writing & Three Publishing Tracks (A / B / C).** Rebuilt [writing.md](skills/open-inquiry/references/writing.md) with strict section module contracts (Modules A–I), seven hard constraints against defensive writing and AI-slop tics, paragraph-level 3-slot micro-architecture, and a 4-pass revision pipeline. Unified delivery into three options: **Option A** ([pdf.md](skills/open-inquiry/references/pdf.md), `render_pdf.py`) for local discussion-paper PDFs, **Option B** ([profiles/Letter.md](skills/open-inquiry/profiles/Letter.md)) for journal/arXiv LaTeX editions, and **Option C** ([profiles/Positioning.md](skills/open-inquiry/profiles/Positioning.md)) for a post-audit literature-positioning, precedent-vs-new ledger, and referee-Q&A dossier PDF.
- **Updated FQH Showcase.** Replaced `showcase/fqh-letter/final-letter/` with the author-rewritten 6-page Letter (`main.pdf`) and 31-page Supplemental Material (`supplement.pdf`) (2026-12-21 self-written edition, compiled PDFs only), adding the screened-Coulomb exclusion with full author ownership across both manuscripts, while explicitly noting `baseline-autonomous/` as the **Open Inquiry Kit v2.1.1** autonomous baseline. The author's revised LaTeX sources are not redistributed. This revision also unifies the screening-length symbol to $\xi_{\rm sc}$ (main Eq. 11) and the contact-parent coefficient to $h_1 H_1$ (SM Table S1 / Theorem S14.1), and repaginates the SM references (31 pp.).
- **Manifest Consistency Cleanup.** `validation/transfer/interruption/pre-reader/SHA256SUMS` now lists only the five redistributed report-subset files; `figure.py` and `README.md` point to the byte-identical preserved evidence one level up in `validation/transfer/`, removing stale entries for files never shipped in that directory.
- **Guides, Distribution & Tests.** Shipped refreshed 4-page bilingual guides, a worked Chinese research article ([写作示例.pdf](guide/写作示例.pdf)), `--lang zh` installer support, five archived v3 workflow snapshots, `validation/test_v3.py`, and `validation/check_release.py`.

### Migration

Inspect local modifications with `python3 install.py ../my-inquiry --diff`, save custom edits, and upgrade with `--upgrade`. Existing problem cards and journals stay in place. Legacy checkpoints remain readable; new saves use schema 3 with exact single-label `status`, `audit`, and `delivery` fields. Start `inquiry/claims.json` when multi-claim dependencies warrant it, and avoid alternating different kit versions against the same journal.

---

## Open Inquiry Kit v2.1.1 (Author-attributed Letter, Aligned Disclosures & Zenodo/GitHub Release)

Final polish on top of v2.1.0 for GitHub and Zenodo readiness:
- **Author-attributed final Letter**:
  - Added author signature (**Hongyi Liu**, School of Science, Westlake University) and a bold **AI-Assisted Research Disclosure** to [`showcase/fqh-letter/final-letter/main.tex`](showcase/fqh-letter/final-letter/main.tex) and recompiled a balanced 7-page `main.pdf` alongside the 55-page `supplement.pdf`.
- **Aligned Data Availability & Stage 1 vs. Stage 2 factual comparison**:
  - Updated `Data availability` in `main.tex` and [`showcase/fqh-letter/README.md`](showcase/fqh-letter/README.md) (Option B) to match the exact packaged files cleanly without bundling private audit/solver scripts.
  - Corrected the Stage 1 vs. Stage 2 table across `README.md`, `README.zh-CN.md`, `VALIDATION.md`, `VALIDATION.zh-CN.md`, and `showcase/fqh-letter/README.md` to credit Stage 1 accurately for $s_4 = s_4^0 + \epsilon$, $\Delta s_6/R^4 \to \epsilon/24$, both circular shear weights, and $(U,V)$ scaling, while highlighting Stage 2's five new breakthroughs (Thm. S9.2, Thm. S12.1, Thm. S11.1, Thm. S14.1, and Secs. S13/S16).
- **Fixed Chinese guide template pointer**:
  - Updated Chapter 2 of [guide/开放问题研究使用指南.md](guide/开放问题研究使用指南.md) to explicitly point Chinese readers to `examples/problem-card.template.zh-CN.md` and rebuilt the 9-page PDF.

---

## Open Inquiry Kit v2.1.0 (GitHub & Zenodo Public Release)

International English-first release prepared for GitHub and Zenodo distribution, bundling a real-world fractional quantum Hall Letter showcase alongside the independent weighted-ring transfer validation.

### Highlights in v2.1.0
- **English-first documentation & guides**:
  - Rewrote [README.md](README.md), [VALIDATION.md](VALIDATION.md), [RELEASE.md](RELEASE.md), [guide/README.md](guide/README.md), [examples/](examples/), and bundled `assets/` in crisp default English, with prominent links to Chinese counterparts ([README.zh-CN.md](README.zh-CN.md), [VALIDATION.zh-CN.md](VALIDATION.zh-CN.md), [examples/problem-card.template.zh-CN.md](examples/problem-card.template.zh-CN.md)).
  - Added full English User Guide ([guide/USER_GUIDE.md](guide/USER_GUIDE.md) and [guide/USER_GUIDE.pdf](guide/USER_GUIDE.pdf)) alongside the synced Chinese User Guide ([guide/开放问题研究使用指南.md](guide/开放问题研究使用指南.md) and [guide/开放问题研究使用指南.pdf](guide/开放问题研究使用指南.pdf)).
- **Real-world FQH Letter showcase ([`showcase/fqh-letter/`](showcase/fqh-letter/))**:
  - Included **both** Stage 1 (`baseline-autonomous/`: 5-page Letter + 15-page SM from direct Harness + Skills execution) and Stage 2 (`final-letter/`: compilable Letter LaTeX source + 7-page compiled Letter + 55-page SM PDF after human-guided follow-up rounds and manual author rewriting of the main Letter).
  - Documented full transparency: developed with `GPT-6.2 Astra` (~50% of one \$100 Pro weekly quota); main Letter thoroughly reviewed and manually rewritten by the author; 55-page SM remains AI-written and unpolished; author takes full responsibility for scientific content.
- **Removed DOCX artifacts & added open-source metadata**:
  - Removed buggy `.docx` guide outputs and simplified [guide/build.py](guide/build.py) to deterministic Markdown-to-PDF builds for both English and Chinese guides.
  - Added standard MIT [LICENSE](LICENSE) and [CITATION.cff](CITATION.cff) for GitHub and Zenodo indexing.
- **Fixed `validation/transfer/SHA256SUMS` packaging bug**:
  - Preserved subdirectory `SHA256SUMS` manifests inside the release archive so the documented rebuild commands in [validation/transfer/README.md](validation/transfer/README.md) succeed cleanly without missing-file errors.

---

## Open Inquiry Kit v2.0.1

Targeted hardening release on top of v2.0.0:
1. Added `RECOVERY_PENDING_CONFIRMATION` authorization-rollback protection in [journal.py](skills/open-inquiry/scripts/journal.py) and dual fault-injection tests in [validation/test_recovery.py](validation/test_recovery.py), plus explicit documentation of `verify`'s checking scope.
2. Scoped the discriminating-action rule to major research decisions and resource commitments while allowing bounded free derivation/structure exploration; strictly separated `OPEN` (any unclosed proof) from `CONDITIONAL` (closed proof under explicit extra hypotheses).
3. Added complete optional [profiles/Letter.md](skills/open-inquiry/profiles/Letter.md) author-reading profile.
4. Verified complete private provenance index in the author's local `retrospective/` while keeping private logs out of public releases.

---

Verify file integrity from the kit root with:

```bash
sha256sum -c SHA256SUMS
```
