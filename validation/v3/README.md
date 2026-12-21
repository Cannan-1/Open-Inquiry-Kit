# Workflow Test Cases (`validation/v3/`)

This directory archives five self-contained scenarios run against the 3.0 workflow ([scenarios](../scenarios/)):

- **`ordering/`** — Constructive optimization and induction for distinct adjacent pairs on a finite row, paired with an executable row verifier (`inquiry/verify.py`).
- **`records/`** — Descriptive inference from incomplete aggregate totals, characterizing all 41 feasible team rate differences and the minimal 3-way report required to settle the ranking.
- **`sampler/`** — Universal impossibility proof for worst-case finite-cap fair-bit extraction, followed by an in-scope deepening step deriving expected-cost bounds.
- **`evidence/`** — Bounded partial-evidence audit keeping the unobservable batch damage count `OPEN` while proving the exact attainable range 8–18 and delivering a complete report (`delivery: DELIVERED` with `stop_reason`).
- **`revision/`** — Standalone four-section manuscript edit preserving measured alert rates while removing unsupported claims, with no `.research-journal/` created.

The four research projects retain their working evidence, claim graphs (`inquiry/claims.json`), checkpoints (`.research-journal/`), and deliverables. [reader.md](reader.md) records a standalone readability check on the `revision` and `records` outputs that directly informed the writing and cold-read guidelines.

Verify all four checkpoints, claim graphs, live evidence, and recomputed finite checks from the kit root with:

```bash
python3 validation/check_release.py
```
