# Review a frozen body of work

Use for authorized multi-reviewer work or full source verification under a user-signed `campaign` [dispatch route](dispatch.md) with `packets` enabled. Commands below follow `python .agents/skills/open-inquiry/scripts/inquiry.py --round r1` from the research root. Choose a new round after changes and keep one writer.

1. Adapt [scope](../assets/scope.template.json) to `inquiry/scope.json`. Inventory original files independently of the graph. Include every retained proof, appendix, key constant, check and output required by the mandate. Use one file per review unit. Mark numeric jobs `constant` or `computation` with role `recompute`. Declare shared read-only context and explicit export globs. Check `audit coverage --inventory`. Resolve omissions, including units attached only to open claims. A claim receipt covering a file is not a line-by-line review.
2. Save the checkpoint. Run `freeze` then `audit plan --agents 3`. Set the count between number of roles and tasks. Allocate one context per slot. A builder constructs, a critic attacks, a rebuilder derives from a clean question and a recomputer checks constants. For rebuild jobs set `blind_inputs` by proof path to a separate question file. Inspect it for leaks. Give authorized reviewers only their packet from the returned folder, in isolated contexts without access to the project or prior reasoning. Record unavoidable exposure honestly.
3. Keep responses from reviewers at new stable paths outside the frozen globs. Use `audit submit returns/one.json` per slot. The full receipt is pinned. A changed receipt invalidates coverage. Use `audit coverage` to list missing or unresolved assignments. `audit objections` returns objections and blind derivations. Compare these with the originals. Use the returned template for `audit reconcile returns/decision.json`. A separate adjudicator records reasoning and CONFIRMED or REVISE. Never dismiss a defect to finish a round.
4. Revisions require a fresh freeze. Before planning round r2, use `audit carry r1` to preview eligible direct checks. Remove any doubtful entries. Confirm unchanged dependencies, reviewer and reason, then use `audit carry r1 --approval returns/carry.json`. Every prior reconstruction or objection requires fresh work. No chained reuse. Use `release verify` for all registered evidence and presentation. Resolve stale graph checks first. `release pack outputs/paper.zip` writes only explicitly selected deliverables inside an existing directory. Keep exports outside input globs. Verify the journal again at handoff.

Exit 2 means incomplete coverage or a requested revision. Exit 1 reports an invalid input or hold. Cross-check `inquiry/scope.json` against the author's mandate independently so no deliverable or proof file is omitted from declared globs.

## Optional review, then strengthen

Use only within authorized research. A review-only mandate ends with the verdict. Freeze fixes the audit inputs. A freeze on exploration, handoff, stop or protected reserve ends new research. An independent critic submits the original findings first. Resolve all objections, verify full coverage and leave receipts untouched.

For a signed `campaign` with `packets`, an active checkpoint and a verified round, prepare a separate request outside the frozen inputs. Use the exact digest returned by `audit submit`, a file from the accepted critic slot, a distinct future reviewer and the actual authorization and uncommitted budget. Example values are illustrative.

```json
{
  "mode": "review_then_strengthen",
  "receipt": "<digest returned by audit submit>",
  "source": "proof/L.md",
  "goal": "improve_bound",
  "next_reviewer": "<different reviewer>",
  "authorization": "<current instruction allowing further research>",
  "unit": "min", "remaining": 12, "reserve": 8, "limit": 4
}
```

Run `audit strengthen critic-1 --request inquiry/extension.json` with the same `--round`. Choose one goal from `drop_assumption`, `improve_bound`, `shorter_proof` or `generalize`. The read-only preview checks the pinned receipt, accepted critic role, source, reviewer names, stated reserve and any recorded focus budget. `PROPOSAL_ONLY` cannot validate identity, natural-language permissions or other live commitments. It launches no work and reserves no funds.

Recheck actual authority, clock and shared budget before assigning anything. Save a candidate at a new path outside the original inventory. State the exact improvement, assumptions, proof and remaining gap, or the first failed step. Its author cannot independently review it. Require a fresh round and a different reviewer before using the stronger result. Keep the original verdict even if the extension fails.
