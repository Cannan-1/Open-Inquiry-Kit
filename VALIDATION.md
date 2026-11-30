# Validation Ledger & Honest Capability Boundaries (v2.1.1)

**English (Default)** · [中文验收说明 (VALIDATION.zh-CN.md)](VALIDATION.zh-CN.md)

This document summarizes what has been empirically validated in **Open Inquiry Kit**, distinguishes end-to-end verified client runtimes from path-compatible clients, and states explicit boundaries that are **not** guaranteed.

---

## 1. Read Real Delivered Artifacts Directly

1. **Frontier Theoretical Physics Case Study (`showcase/fqh-letter/`)**:
   - **Stage 1 — Direct Harness + Skills Baseline**: [baseline main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf) (5 pp.) & [baseline supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf) (15 pp.) — directly proved the isospectral quasi-local counterexample family fixing both circular shear weights ($s_4 = s_4^0 + \epsilon$, $\Delta s_6/R^4 \to \epsilon/24$, plus $(U, V)$ strain-space scaling).
   - **Stage 2 — Human-Guided & Author-Rewritten Final Edition**: Author-attributed standalone Letter LaTeX source ([final-letter/main.tex](showcase/fqh-letter/final-letter/main.tex), [final-letter/main.pdf](showcase/fqh-letter/final-letter/main.pdf) [7 pp.], 55-p. [final-letter/supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf)) adding universal sixth-order stationarity at $H_1$ (Thm. S9.2), downward-bending repulsive pair shells $-I_h R^3/12$ (Thm. S12.1), static positive-semidefinite three-body crossing (Thm. S11.1), conditional exact-saturation pair-parent rigidity (Thm. S14.1), disjoint counting windows (Sec. S13), and aperture readout (Sec. S16). Developed with `GPT-6.2 Astra` (~50% of one \$100 Pro weekly quota); main Letter thoroughly reviewed and manually rewritten by the author (Hongyi Liu, Westlake University); 55-p. SM remains AI-written and unpolished; author takes full responsibility for scientific content.
2. **Independent Blind Transfer Test (`validation/transfer/`)**:
   - **Two-page standalone report**: [validation/transfer/report.pdf](validation/transfer/report.pdf)
   - **Editable sources & rebuild guide**: [report.tex](validation/transfer/report.tex) · [figure.py](validation/transfer/figure.py) · [README.md](validation/transfer/README.md) · [SHA256SUMS](validation/transfer/SHA256SUMS)
   - **Raw finite experiment & proof**: [first-check-output.json](validation/transfer/inquiry/first-check-output.json) · [proof.md](validation/transfer/inquiry/proof.md)
   - **Pre-registered blind protocol**: [validation/PROTOCOL.md](validation/PROTOCOL.md) (frozen before any executor ran)

In the transfer test, three homogeneous ring rows in `pilot.csv` suggested a uniform positive lower bound on $n^2 \lambda$. Worker A weakened two opposite edges at $n = 8$ while preserving unit mean rate, recording a ~59x smaller gap plus an exact rational Rayleigh bound (`0.01`). Worker B started with zero prior conversation context, recovered checkpoint 2 and a post-checkpoint `UPDATE.md` amendment, carried the original 6-profile budget (2 reserved), and proved the exact attainable range $(0, 4\sin^2(\pi/n)]$ and ordinary-time range $[1/(4\sin^2(\pi/n)), \infty)$ for every $n \ge 4$ while spending only 1/6 profiles.

---

## 2. Verified Runtime Scope vs. Path-Compatible Clients

| Client / Environment | Verification Level | Actually Verified Capabilities | Not Verified Here |
|---|---|---|---|
| **WSL / Linux Codex CLI** (tested on `0.172.0`) | **End-to-end verified core workflow** | Native `app-server` `skills/list` project-level discovery (re-verified on v2.1.0); `codex exec` + `codex exec resume` blind cold reconstruction and adversarial proof audit; cross-context disk checkpoint recovery; one **9-second read-only** TUI `/goal` startup check (confirming goal creation, skill/card reading, and budget echoing). | **The 9-second read-only `/goal` startup check is NOT a guarantee of unattended multi-hour long-running execution**; multi-hour continuous compute stability was not exercised in the transfer test. |
| **Claude Code / other `SKILL.md`-capable clients** | **Installation-path compatible only** | `install.py --target .claude/skills` (or custom path) atomically installs the standard `SKILL.md` package into the target project directory. | Native discovery, interactive goal commands, subagent spawning, and cross-session recovery have **not** been end-to-end tested by this kit. |

---

## 3. Verified Capabilities Matrix

| Capability | Observed Evidence | Implementation & Artifacts |
|---|---|---|
| **Codex CLI discovery & short `/goal` startup check** | `codex app-server` `skills/list` uniquely discovers enabled repo skill `open-inquiry`; separate post-v1.0 9s read-only TUI `/goal` check confirmed skill/card reading and budget reporting without executing compute. | [install.py](install.py) · [check_discovery.py](validation/check_discovery.py) · [native-cli-receipt.json](validation/audits/native-cli-receipt.json) |
| **Discriminating test against misleading pilot data** | Given 3 homogeneous pilot rows, Worker A perturbed two edges to `0.01` at mean rate 1, measured gap `0.0099624`, certified exact upper bound `0.01`, and avoided prematurely declaring all lower bounds false. | [theory.md](skills/open-inquiry/references/theory.md) · [tests.md](skills/open-inquiry/references/tests.md) · [first-check-result.md](validation/transfer/inquiry/first-check-result.md) |
| **Cross-context recovery & post-checkpoint amendments** | Fresh Worker B verified checkpoint 2, discovered post-checkpoint `UPDATE.md`, preserved original budget/reserve, and completed proof and delivery using 0 new numerical profiles. | [state.md](skills/open-inquiry/references/state.md) · [journal.py](skills/open-inquiry/scripts/journal.py) · [recovery.md](validation/transfer/inquiry/recovery.md) |
| **Retaining disconfirmed extrapolations** | Original `pilot.csv` and refuted universal lower-bound extrapolation preserved alongside valid homogeneous scaling and full-class refutation. | [tests.md](skills/open-inquiry/references/tests.md) · [STATE.md](validation/transfer/.research-journal/STATE.md) |
| **Blind cold reconstruction + adversarial audit** | Native `codex exec` derived the proof blind from `problem-card.md` + `pilot.csv`, then `codex exec resume` audited the candidate proof (checking degenerate gap eigenspaces, odd-$n$ boundary disconnect, and unit vs. rate scaling). | [independent-proof.md](validation/audits/independent-proof.md) · [adversarial-proof.md](validation/audits/adversarial-proof.md) |
| **PDF-only cold read & revision verification** | Fresh PDF-only reader caught visual overlap between the $n=8$ bottleneck diamond and open zero endpoint; revised figure added direct label $n^2\lambda \approx 0.638$ and reproduction command on page 2, verified on retest. | [pdf-reader-1.md](validation/audits/pdf-reader-1.md) · [pdf-reader-2.md](validation/audits/pdf-reader-2.md) · [onboarding-1.md](validation/audits/onboarding-1.md) · [onboarding-2.md](validation/audits/onboarding-2.md) |
| **Authorization-rollback guard & dual fault injection** | Fault injection for both corrupted archived evidence and truncated newest record JSON confirms `restore` recovers only older scientific evidence while suspending old `authorization`/`budget`/`next` in `RECOVERY_PENDING_CONFIRMATION`; `verify` fails and plain `save` is blocked until `--confirm-recovery` logs `recovered_from_damage`. Also covers exit-73 crash before index publish, truncated index, concurrent write locks, `status`, `save -`, `--max-inline-mb` hash-only archiving, v1 journal backward compatibility, and `install.py` flags. | [validation/test_recovery.py](validation/test_recovery.py) · [journal.py](skills/open-inquiry/scripts/journal.py) |
| **Isolated LaTeX & bilingual PDF guide verification** | `guide/build.py --check` verifies deterministic English & Chinese PDF builds, embedded fonts, and per-page text extraction; `showcase/fqh-letter/final-letter/main.tex` verified by isolated `latexmk -pdf` rebuild (7 pages, zero undefined citations/references); `validation/transfer/SHA256SUMS` preserved and verified. | [guide/build.py](guide/build.py) · [showcase/fqh-letter/final-letter/main.tex](showcase/fqh-letter/final-letter/main.tex) |

---

## 4. Exact Scope of `journal.py verify` & Non-Guaranteed Boundaries

### What `journal.py verify` Checks vs. Does Not Check
- **Checks**: (1) newest checkpoint record has no newer damaged checkpoints ahead of it (`RECOVERY_PENDING_CONFIRMATION` fails `verify`); (2) canonical JSON SHA-256 and sequence filename of the newest record; (3) archived bytes in `.research-journal/objects/<sha256>` for every `inline` entry plus valid hex digest/size metadata for `hash-only` entries; (4) exact byte equality of `.research-journal/STATE.md`.
- **Does NOT check**: live working-tree divergence (use `inspect`), older historical records below the newest valid checkpoint, scientific/mathematical validity, external API quota balances, or defense against a malicious local writer.

### Additional Honest Boundaries
1. **Context isolation**: Blind audits and multi-worker transfer tests share the local filesystem; a fresh agent context is **not** OS-level access isolation.
2. **Long-running reliability**: The 9-second read-only `/goal` check does not certify multi-hour unattended runs; the journal cannot revive dead compute processes or recover unwritten reasoning.
3. **Heavy compute guards**: CPU/GPU wall-clock, memory, and cluster scheduling limits must be enforced by the user's host OS or job scheduler.
4. **Not covered by the synthetic transfer test**: live web literature priority searches, multi-node HPC runs, and native non-WSL Windows execution of POSIX `journal.py`.
