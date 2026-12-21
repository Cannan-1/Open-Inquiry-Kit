# Validation & Case Studies (Open Inquiry Kit 3.0.0)

[中文](VALIDATION.zh-CN.md) · [README](README.md) · [v3 Workflow Cases](validation/v3/README.md)

## Automated Test Suite

Run all verification commands from the extracted kit root using Python 3.10+ (standard library only; use `python` on Windows if appropriate):

```bash
python3 validation/check_release.py
python3 validation/test_recovery.py
python3 validation/test_v3.py
```

- **[`validation/check_release.py`](validation/check_release.py)**: Verifies root and transfer `SHA256SUMS` manifests, validates all four v3 project checkpoints, live evidence, and claim graphs on isolated copies, checks the revision output, and independently recomputes finite verification counts (924 balanced binary records under linear and circular boundaries, 41 routing rate differences, shipment damage bounds, alert rates, and the adjacent-label row).
- **[`validation/test_recovery.py`](validation/test_recovery.py)**: Exercises crash interruption before index publish, truncated index recovery, corrupted evidence blobs, truncated checkpoint records, concurrent writer locking, stale base rejection, stdin drafts, hash-only large evidence, legacy journal compatibility, and installer upgrades.
- **[`validation/test_v3.py`](validation/test_v3.py)**: Covers complete deletion of the newest checkpoint record (including amendment loss in a copied historical fixture), unreadable `HEAD` fail-closed behavior, exact enum validation across `status`/`audit`/`delivery`, `OPEN` delivery with required `stop_reason`, transitive claim-graph staleness, eight malformed-graph rejections, Chinese card installation, dry-run `--diff`, and internal skill link integrity.
- **Publishing check** ([`guide/README.md`](guide/README.md)): Run `python3 guide/build.py --check` to rebuild the English guide, Chinese guide, and Chinese research example (4 pages each), verifying page bounds, font embedding, text extraction, outlines, footers, recomputed figure SVG, and 108 dpi page-by-page rendering match.

## Workflow Scenarios (`validation/v3/`)

Five self-contained scenarios cover constructive proof, incomplete-record refutation, universal impossibility with deepening, bounded `OPEN` delivery, and journal-free manuscript revision:

| Scenario | Outcome | Artifacts |
|---|---|---|
| [Adjacent labels](validation/scenarios/ordering.md) | Pivoted from a failed repeating layout to an 11-gap optimal construction, then proved the general $k \ge 3$ induction | [Report](validation/v3/ordering/deliverables/adjacent-labels.md) · [Verifier](validation/v3/ordering/inquiry/verify.py) |
| [Routing totals](validation/scenarios/records.md) | Characterized all 41 feasible team rate differences and identified the minimal 3-way aggregate measurement settling the ranking | [Report](validation/v3/records/deliverables/routing-comparison.md) |
| [Random bits](validation/scenarios/sampler.md) | Ruled out every finite worst-case exact sampler and derived upper/lower bounds on expected sample cost | [Proof](validation/v3/sampler/deliverables/proof-note.md) |
| [Shipment audit](validation/scenarios/evidence.md) | Kept the unobservable batch count `OPEN`, proved the exact range 8–18, exhibited compatible witnesses 15 and 16, and delivered cleanly | [Report](validation/v3/evidence/deliverables/shipment-audit.md) · [STATE.md](validation/v3/evidence/.research-journal/STATE.md) |
| [Editing only](validation/scenarios/revision.md) | Rewrote four manuscript sections preserving alert rates while removing unsupported safety/reliability claims, without initializing a journal | [Revision](validation/v3/revision/response.md) · [Cold-read notes](validation/v3/reader.md) |

## Journal & Claim-Graph Architecture

- **Cross-platform locking & atomic updates**: POSIX uses directory `flock` + `fsync`; Windows uses byte-range locking on `.writer.lock` with flushed temp files and atomic same-directory `os.replace`.
- **High-water rollback protection**: `.research-journal/HEAD` and `STATE.md` track the highest observed checkpoint sequence so missing or damaged newer records trigger `RECOVERY_PENDING_CONFIRMATION`, suspending older `authorization`, `budget`, and `next` control fields until explicitly re-confirmed with `--confirm-recovery`.
- **Verification commands**: `journal.py verify` checks the newest checkpoint's canonical SHA-256, archived evidence integrity, and `STATE.md` exact match; `journal.py inspect` diffs live workspace files and surfaces post-checkpoint artifacts; `claims.py check` validates DAG acyclicity, dependency status rules, and transitive SHA-256 `basis` fingerprints.

## Real-World & Transfer Case Studies

1. **Fractional Quantum Hall Letter Showcase ([`showcase/fqh-letter/`](showcase/fqh-letter/README.md))**
   - **v2.1.1 autonomous baseline**: [main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf) (5 pp.) & [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf) (15 pp.) — direct autonomous output of **Open Inquiry Kit v2.1.1** (`GPT-6.2 Astra`), proving the isospectral quasi-local counterexample family at fixed circular shear weights ($s_4 = s_4^0 + \epsilon$, $\Delta s_6/R^4 \to \epsilon/24$, plus $(U,V)$ scaling).
   - **Author-rewritten revised edition (2026-12-15)**: Complete compilable LaTeX for **both** the 6-page Letter ([main.tex](showcase/fqh-letter/final-letter/main.tex), [main.pdf](showcase/fqh-letter/final-letter/main.pdf)) and the 30-page Supplemental Material ([supplement.tex](showcase/fqh-letter/final-letter/supplement.tex), [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf), 16 `sections/*.tex`, 10 vector figures)—both completely rewritten and independently verified by the author (**Hongyi Liu**, Westlake University), adding the Gaussian-screened Coulomb potential exclusion alongside linear stationarity at $H_1$, opposite static curvatures, exact-saturation radial-pair rigidity, counting windows, finite-sphere checks, and aperture probes.
2. **Weighted-Ring Spectral-Gap Transfer Study ([`validation/transfer/`](validation/transfer/README.md))**
   - Two-page standalone report ([report.pdf](validation/transfer/report.pdf)) with editable LaTeX ([report.tex](validation/transfer/report.tex)), figure script ([figure.py](validation/transfer/figure.py)), raw outputs, multi-session checkpoint recovery across a post-checkpoint `UPDATE.md` amendment, and cold-read revisions.
