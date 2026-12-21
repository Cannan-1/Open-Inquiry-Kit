# Track interdependent results

Use `inquiry/claims.json` for multiple results whose dependencies could change the answer. For a single uncomplicated claim the draft fields suffice. Start from [the template](../assets/claims.template.json). Keep detailed proofs and measurements in separate files. Choose the original question as `target`. Summarize other claims separately.

- Each node has a stable id, exact statement, assumptions, status, audit, `depends_on` and `evidence`. Use arrays of strings for the assumptions, dependency ids and project-relative evidence files. Use forward slashes in paths. Only include logically necessary facts. Document the precise direction of each implication in the proof, especially when using the negation of a refuted claim.
- For `OPEN` include `gap`. For `CONDITIONAL` include `extra` and a closed proof with every added assumption identified. Keep the original unconditional question as its own node. `SUPERSEDED` needs a live replacement id or a chain to one. Preserve the old evidence.
- Every settled or empirical node requires evidence. Deductions cannot depend on empirical or unclosed nodes. A conditional node may use other conditional results when their assumptions are carried through. Keep a descriptive observation separate from a hypothesis about a population.

From the project root, with the default installation, run the following commands (replace ids with your own).

```bash
python3 .agents/skills/open-inquiry/scripts/claims.py affected L1
python3 .agents/skills/open-inquiry/scripts/claims.py ack L1 Q
python3 .agents/skills/open-inquiry/scripts/claims.py check
```

Use `affected` before changing a lemma. Review listed dependents, including captions and summary text. Fix the evidence and status first. After actual verification, `ack` stores a fingerprint of each named claim and its transitive inputs in dependency order. It edits only the graph, never promotes a verdict or marks an audit independent. One writer owns the graph. Avoid editing it while recording a review.

`check` detects stale fingerprints, missing references, cycles and unsupported dependency statuses. A change in a reviewed input requires a fresh examination of affected conclusions. Reopen unsupported nodes as `OPEN`, provide a gap, reset audit to `PENDING` or `DISPUTED` and remove their stale `basis`. A new OPEN node with pending review needs no fingerprint. Use separate evidence files to limit unnecessary rechecks. An evidence file containing the graph or derived fingerprints would create a feedback loop.

When the graph exists, `journal.py save` checks the live graph, requires the draft's status and audit to match its target, and includes the graph and its evidence automatically. Review the proof against the declared dependencies and check the direction of each implication.
