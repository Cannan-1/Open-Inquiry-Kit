# Design Discriminating Computations and Exact Certificates

## When to Load

Load this module **before** running a numerical experiment, symbolic check, finite search, or counterexample construction—and whenever converting finite observations into rigorous conclusions.

## 1. Pre-Register Before Running

Write a short pre-registration note in `inquiry/` *before* executing the computation:
- **Target implication**: which two live explanations/hypotheses the test separates, and what each possible outcome will change.
- **Exact specification**: observable definition, sign/normalization conventions, units, baseline/control case, parameter sweep, and resource cap.
- **Controlled variation**: change one identifying condition at a time.
- **Cross-definition & arithmetic checks**:
  - When multiple definitions agree in the target limit, evaluate them on the **exact same samples/instances**.
  - Where numerical error is a real risk, pair direct/analytic differentiation or solver output with a signed-step check or independent arithmetic/implementation check.
- **Resource guards**: For non-trivial runs, enforce the project's authorized CPU/memory/wall-clock limits and stay inside the remaining budget.

## 2. Preserve All Raw Evidence

- Save raw inputs, raw outputs, exact script/code version, units, definitions, residuals, and exit status inside `inquiry/`.
- **ALWAYS** retain interrupted, negative, unexpected-sign, or unsupported runs. Never selectively keep sizes, parameters, or plots that favor an expected narrative.

## 3. Separate Three Epistemic Levels

Never blur these three levels in notes, checkpoints, or reports:

| Level | What it establishes | Example |
|---|---|---|
| **1. Measured finite object** | Floating-point or empirical reading on specific finite instances (`EMPIRICAL_SUPPORT` only). | Eigenvalue scan, finite-size ED/Monte Carlo, empirical runtime curve. |
| **2. Exact finite certificate** | Deductive fact about a specific finite object. | Exact matrix/operator with rational/integer minor, symbolic identity, interval-arithmetic enclosure, explicit algebraic inequality, or verified counterexample instance. |
| **3. Target-class conclusion** | General statement across the authorized class (`PROVED` / `REFUTED` / `CONDITIONAL`). | Requires an explicit bridge past the finite object—OR a single admissible finite counterexample against an explicitly finite universal claim. |

### Rules for Exact Certificates & Bridges

- State the exact **logical direction** the witness certifies (for example, a nonzero minor modulo one prime certifies nonzero rank over the rationals/integers, whereas zero modulo one prime does **not** certify zero over $\mathbb{Q}$).
- Explicitly verify exceptional parameter values, basis/sector coverage, and non-vanishing denominators.
- Extending a finite certificate to an infinite or general target class requires an **independent bridge** (e.g., embedding, uniform estimate, variational principle, scaling/thermodynamic limit theorem, or valid reduction) with all hypotheses stated. List any missing bridge inputs explicitly.

## 4. Respond to Disagreement and Resolution Limits

1. When signs or trends depend on the estimator or discretization, preserve **both** definitions and values on the common input.
2. Check whether finite size or resolution actually reaches the asymptotic/discriminating regime *before* spending budget to tighten solver tolerance.
3. Re-label any affected claim (`EMPIRICAL_SUPPORT` / `SUPERSEDED` / `OPEN`) and choose either a better-resolved probe or an exact witness.
4. **Exit criterion**: Stop computing once the result has a reproducible scope and changes (or settles) the target decision.

## Output Contract

Return in `inquiry/`: (1) pre-registration note, (2) executable script + raw output artifacts, (3) exact witness/certificate statement (if applicable), and (4) explicit separation of finite result vs target-class implication.
