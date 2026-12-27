# Track dependent claims

Use the journal alone for a simple claim. Under a [compact or campaign route](dispatch.md), use [schema 2](../assets/claims.template.json) in `inquiry/claims.json` for interdependent results or independent review. Use [schema 3](routes.md) only when authorized under a user-signed `campaign` route for alternative proofs or contract-bounded local rechecks. Neither graph requires focus or scope files. Preserve existing formats unless migration is requested. Use one writer, separate proof files and canonical relative paths with forward slashes.

**Goal.** Keep `target` fixed on the author's original proposition. Optional `active_target` names a live subproblem. Its verdict never replaces the project's. Keep the original id, statement, assumptions and draft problem stable. See [state](state.md) for an authorized change.

**Nodes.** Supply id, exact statement, assumptions, status, audit, depends_on and evidence as in the template. Settled nodes require evidence. Include `gap` for OPEN, a single named `extra` premise for CONDITIONAL, and `replacement` for SUPERSEDED. A conditional proof is separate from the original question. Preserve earlier evidence.

**Using a lemma.** For a settled claim, carry each dependency's assumptions and conditional extra forward verbatim, or discharge them explicitly. Use short stable names defined in the proof. If L requires H and A proves H, give Q these fields.

```json
{
  "depends_on": ["L", "A"],
  "uses": {"L": {"via": {"H": "A"}}}
}
```

A must have status PROVED, statement `H` and hypotheses already held by Q. Derive a separate intermediate lemma for more complex transfers. For a refuted dependency R use `"uses": {"R": {"negated": true}}` and prove the inference from its negation. Combine `negated` and `via` when needed. No deduction may rely on an empirical finding or open step. Check implication direction and actual mathematical meaning by hand.

**Review.** Run commands from the project root, using the installed script path.

```bash
python .agents/skills/open-inquiry/scripts/claims.py affected L
python .agents/skills/open-inquiry/scripts/claims.py ack L A Q
python .agents/skills/open-inquiry/scripts/claims.py check
```

For a pre-edit estimate run `inquiry.py impact inquiry/proof.md`. Review listed dependents. Acknowledge verified inputs in dependency order. Reopen unsupported claims with a gap, reset audit and remove their old basis and review link. Preserve the historical review file. For INDEPENDENT, obtain `basis Q` from the script, then link `review` to a separate JSON receipt for that precise version. Require `claim`, `basis`, `reviewer`, `exposure`, `finding` and `outcome` equal to `ACCEPTED`. Record the actual review receipt accurately.

**Prose.** List separately editable outputs under top-level `presentation`. Keep the actual proof or data in node evidence. If the manuscript is the only proof, retain it as evidence until the proof is preserved separately. After checking captions, numbers and scope run `ack-presentation` then `check --delivery`. Text edits require a new presentation check. Scientific edits propagate to dependent claims and presentation. Save archives both.

**Upgrade.** Existing versionless snapshots remain readable. Run `check --strict` to locate unmatched assumptions. To migrate, add `"schema": 2`, reconcile premises, obtain any necessary receipts and review before acknowledging affected claims. Never bulk-ack unseen revisions.
