# Validation & Archived Case Studies (Open Inquiry Kit 3.2.0)

[中文](VALIDATION.zh-CN.md) · [Project Home](README.md) · [Technical Principles](ARCHITECTURE.md) · [v3 Workflow Cases](validation/v3/README.md)

## Run All Six Offline Test Suites

Execute from the extracted kit root using Python 3.10+ (standard library only, completely offline; replace `python3` with `python` on Windows as needed):

```bash
python3 validation/check_release.py
python3 validation/test_recovery.py
python3 validation/test_v3.py
python3 validation/test_v31.py
python3 validation/test_v32.py
python3 validation/test_guard.py
```

| Test Suite | Coverage & Verified Invariants |
|---|---|
| [`check_release.py`](validation/check_release.py) | Verifies root and transfer `SHA256SUMS` manifests, validates all four v3 project checkpoints and claim graphs on isolated copies, and recomputes 924 balanced binary sequences, 41 routing rate differences, shipment bounds, and adjacent-label rows. |
| [`test_recovery.py`](validation/test_recovery.py) | Tests pre-index crash recovery, truncated index self-healing, corrupted evidence blobs, truncated JSON records, concurrent writer locking, `--hash-only` large files, v1 journal compatibility, and atomic installer upgrades. |
| [`test_v3.py`](validation/test_v3.py) (12 tests) | Covers complete deletion of the newest checkpoint (including `UPDATE.md` amendment-loss holds), unreadable `HEAD` fail-closed behavior, strict enum checks, `OPEN` delivery `stop_reason`, 8 malformed graphs, and skill relative link integrity. |
| [`test_v31.py`](validation/test_v31.py) (11 tests) | Covers immutable `target` anchoring vs. `active_target` switching, inline-archived `--amend-target` notes, `uses.via` conditional premise discharge, `negated` refutations, **scientific vs. presentation dual-track hashing**, and schema-downgrade blocking. |
| [`test_v32.py`](validation/test_v32.py) (20 tests) | Covers **user-signed scale dispatch (anti-forgery checks, `compact` hard-blocking Schema 3 and packet review, card-edit invalidation, and upgrade to `campaign`)**, multi-path proofs, `oik:unit` block hashing, focus-drift warnings, 174-file two-way coverage diffing, leak-free `rebuild` packets, non-self adjudication, and single-hop `carry`. |
| [`test_guard.py`](validation/test_guard.py) (14 tests) | Verifies Schema 2 lazy module imports, default full-tree propagation, direct-plus-indirect edge safety, boundary disabling on unnamed second parents, sibling-unit `quote` spoofing rejection, and legacy import-digest invalidation. |

In a local PDF publishing environment ([`guide/README.md`](guide/README.md)), `python3 guide/build.py --check` also rebuilds the English guide, Chinese guide, and Chinese research example (4 pages each), verifying page-width overflow gates, equation-number collision gates, embedded font programs, and 108 dpi pixel-hash reproducibility.

---

## Five Workflow Scenarios (`validation/v3/`)

| Scenario | Resolution & Verdict | Archived Files |
|---|---|---|
| [Adjacent labels](validation/scenarios/ordering.md) | Pivoted from a failed periodic layout to an 11-gap optimal construction and proved the general $k \ge 3$ induction | [Report](validation/v3/ordering/deliverables/adjacent-labels.md) · [Verifier](validation/v3/ordering/inquiry/verify.py) |
| [Routing totals](validation/scenarios/records.md) | Characterized all 41 feasible team rate differences and found the minimal 3-way aggregate settling the ranking | [Report](validation/v3/records/deliverables/routing-comparison.md) |
| [Random bits](validation/scenarios/sampler.md) | Excluded every finite worst-case exact sampler and derived upper and lower bounds on expected sample cost | [Proof](validation/v3/sampler/deliverables/proof-note.md) |
| [Shipment audit](validation/scenarios/evidence.md) | Kept the unobservable batch total `OPEN`, proved the exact range 8–18 with witnesses 15 and 16, and delivered cleanly | [Report](validation/v3/evidence/deliverables/shipment-audit.md) · [STATE.md](validation/v3/evidence/.research-journal/STATE.md) |
| [Editing only](validation/scenarios/revision.md) | Revised four sections preserving alert-rate facts while removing unsupported safety claims with zero journal setup | [Revision](validation/v3/revision/response.md) · [Cold-read notes](validation/v3/reader.md) |

---

## Real-World & Transfer Case Archives

1. **Fractional Quantum Hall Letter Showcase ([`showcase/fqh-letter/`](showcase/fqh-letter/README.md))**
   - **v2.1.1 autonomous baseline**: 5-page [main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf) and 15-page [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf) produced autonomously with **v2.1.1** (`GPT-6.2 Astra`), proving the fixed-shear isospectral quasi-local counterexample family and $(U,V)$ scaling.
   - **Author-rewritten revised edition (2026-12-21)**: Compiled 6-page [main.pdf](showcase/fqh-letter/final-letter/main.pdf) and 50-page [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf)—**both completely rewritten, independently verified, and owned by the author (Hongyi Liu, Westlake University)**, adding the Gaussian-screened Coulomb exclusion alongside sixth-order linear stationarity at $H_1$, opposite static curvatures, exact-saturation rigidity, counting windows, finite-sphere checks, and aperture probes (revised LaTeX sources are not redistributed).
2. **Weighted-Ring Spectral-Gap Transfer Study ([`validation/transfer/`](validation/transfer/README.md))**
   - Two-page standalone report ([report.pdf](validation/transfer/report.pdf)) with editable LaTeX ([report.tex](validation/transfer/report.tex)), figure script ([figure.py](validation/transfer/figure.py)), multi-session checkpoint recovery across an `UPDATE.md` amendment, and cold-read revisions.

For full architectural diagrams of the high-water rollback guard, signed scale dispatch, and dual-track hashing engine, see **[Technical Principles (`ARCHITECTURE.md`)](ARCHITECTURE.md)**.
