# Independent Audit of Load-Bearing Claims

## When to Load

Load this module whenever a substantive proof, counterexample, key lemma, or final conclusion rests on a contested, subtle, or load-bearing step. Skip for trivial routine calculations.

## 1. Freeze the Audit Packet

Before starting an audit, freeze in `inquiry/`:
- The exact candidate claim (with quantifiers and domain);
- Its explicit dependency list (external theorems, lemmas, numerical/exact certificates);
- The frozen proof or counterexample artifact.

## 2. Two-Pass Audit Protocol

1. **Pass A — Blind Cold Reconstruction**:
   - Provide **only**: the problem statement, exact definitions, admissible object class, verified external facts, and the target claim to test.
   - **Withhold**: the proposed proof, verdict, and prior audit notes.
   - Goal: force reconstruction from primary definitions to surface hidden assumptions or alternative countermodels.
2. **Pass B — Adversarial Step Audit**:
   - Provide the full frozen proof and ask the auditor to find the **first invalid implication**, missing hypothesis, unhandled degeneracy/edge case, sign/normalization discrepancy, or broken boundary limit.
3. **Context integrity**: Give both passes the unredacted scientific domain and actual compute/time costs. Preserve raw audit inputs and raw replies in `inquiry/`.

## 3. Execution Mechanism & Honest Fallback

- **Preferred (True Fresh Context)**: Run Pass A and Pass B in an isolated subagent or a separate fresh CLI session (e.g., `codex exec` / isolated worker).
  - Always record shared filesystem access or prior exposure—a fresh conversation context is **not** OS-level access isolation.
  - On small tasks, one independent reviewer may complete Pass A first, then receive the frozen proof for Pass B in a separately labeled follow-up pass.
- **Fallback (Single-Context Environment)**: If the current runtime cannot spawn an isolated subagent or separate session:
  - Re-derive the claim from raw definitions first, then attack each step adversarially.
  - Label the record **`SELF-CHECK (no independent context)`** and disclose this limitation explicitly in the final deliverable. **NEVER** report a self-check as an independent audit.

## 4. Resolve Objections and Assign Verdicts

1. **Require substantive evidence**: Every objection must be resolved by an actual computation, explicit countermodel, missing-hypothesis repair, or deductive proof of the disputed implication.
2. **Track ripple effects**: Record each objection alongside the resulting revision and every affected downstream claim.
3. **Assign accurate status (strict `OPEN` vs `CONDITIONAL` boundary)**:
   - `PROVED`: every load-bearing step and hypothesis resolved for the stated class.
   - `CONDITIONAL`: **only** when a **complete, closed proof** has been established under explicitly stated additional assumptions beyond the original statement (zero remaining proof gaps under those stated assumptions).
   - `REFUTED`: exhibited admissible violation of the stated claim.
   - `OPEN`: neither proved nor refuted—**any unclosed or incomplete proof MUST remain `OPEN`**, never `CONDITIONAL`.
   - Numerical patterns retain `EMPIRICAL_SUPPORT` separately.
4. **Non-certificates**: Reviewer headcount, votes, file hashes, closed issues, or exit code `0` do **not** certify mathematical validity.
5. **Reopen if needed**: If an objection alters which mechanisms remain viable, return to exploration instead of patching prose.

## Output Contract

Save raw audit inputs, raw replies, and an objection-resolution ledger in `inquiry/` before updating the claim status in `.research-journal/`.
