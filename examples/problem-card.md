# Example Problem Card: Exact Range of Pooled Population Variance

> A minimal self-contained demo card (~3–5 minutes end-to-end) to verify installation, derivation, small numerical checks, and disk checkpoint recovery. For your own research question, copy [problem-card.template.md](problem-card.template.md) (or [problem-card.template.zh-CN.md](problem-card.template.zh-CN.md) for Chinese).

## 1. Core Question & Primary Source
- **Question to answer**: Two non-empty real-valued datasets of equal sample size each have within-group population variance exactly equal to $1$, with no information given about their group means or distributions. What are the exact attainable lower and upper bounds on the pooled population variance of the combined dataset?
- **Primary source**: Self-contained mathematical/statistical exercise for onboarding verification.
- **Scientific significance**: Cleanly distinguishes an attained endpoint from an unattained infinite supremum while testing analytical proof + small numerical witness hygiene.

## 2. Hard Conditions & Exact Scope
- **Object / model class**: Any pair of finite, non-empty real-valued multisets of identical size, each having population variance (denominator $N$, not $N-1$) equal to $1$.
- **Normalization & conventions**: Equal-weight pooling; population variance definition throughout.
- **Quantifiers**: Exact attainable set over all admissible equal-size sample pairs.
- **Non-negotiable conditions**: Do not assume equal group means, do not switch to sample variance ($N-1$), and do not alter equal group weights.

## 3. Answer Criteria
- **`PROVED` requires**: Rigorous algebraic proof characterizing the exact attainable set of pooled population variances, stating explicitly whether endpoints are attained.
- **Concrete witness**: Provide at least one hand-checkable numerical example illustrating attained vs. unbounded behavior.
- **`CONDITIONAL` vs. `OPEN`**: Label `CONDITIONAL` only if a closed proof is completed under explicit extra assumptions; any unclosed proof must remain `OPEN`.

## 4. Existing Materials & Known Leads
- **Verified special cases / local data**: None.
- **Failed routes**: None.
- **Suggested first check**: Construct equal-mean vs. shifted-mean pairs with within-group population variance 1 to test whether within-group variances uniquely determine the pooled variance.

## 5. Budget & Permission Boundaries
- **Compute / usage cap**: Local CPU, at most **10 small numerical runs**, with **2 reserved for independent checking/reproduction**. Analytical derivations do not spend run slots.
- **Allowed environment & network**: This project directory only, local CPU only; no network, publication, or modification of other projects.
- **Reserved for author decision**: Relaxing hard conditions, adding budget, or external publishing.

## 6. Desired Deliverable
- **Format**: Short readable proof note (Markdown or 1-page PDF) plus executable script and raw outputs.
- **Must include**: Final verdict and scope, explicit assumptions, hand-verifiable numerical example, run-budget accounting, and a verified final `.research-journal/STATE.md` checkpoint.
