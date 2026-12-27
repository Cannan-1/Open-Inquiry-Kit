# Multiple proofs and local review

Choose schema 3 for alternative proofs or repeated local rechecks. For a simple chain keep schema 2. Run the installed `scripts/claims.py` from the project. `convert` prints an unsigned preview of a schema 2 graph. Keep the original graph, reviews and project. Validate a copy before migration.

**Structure.** Start from the [example](../assets/paths.example.json). State a claim once with its exact assumptions, verdict, audit and optional `exports` listing constants, regimes or uniformity that consumers rely on. Each proof has an id, evidence, dependencies and optional [uses](claims.md). All inputs of a proof must hold together. One complete current path suffices. An unavailable path contributes nothing. Diagnose every unavailable path with `paths`. An unsupported settled node elsewhere still needs reopening, even if the target has another proof. Give open nodes a gap and optional notes instead of proofs.

**Review.** Run `propose Q direct` and give the printed identifiers with the exact evidence to a reviewer. Record reviewer, actual exposure, finding and outcome in a fresh project-relative JSON receipt. Set outcome to ACCEPTED only after substantive verification. Require a separate reviewer for INDEPENDENT. Use `sign Q direct inquiry/reviews/q1.json` after comparison. Review parents first. Never overwrite an earlier receipt. Check `paths` and `check --delivery` before handoff. Keep independent review of a path distinct from [full source coverage](review.md).

**Upgrading existing schema 3 graphs.** Before upgrading an existing project, keep a backup of the project, graph and receipts together. Run `paths` on a copy first to surface any stale imports or missing excerpt checks, then review affected paths in dependency order. Never auto-sign or mix different checker versions on one live graph.

**Change classes.** A presentation edit needs a presentation check. A proof edit requires a new decision, including `--change editorial`. Update the statement, assumptions or `exports` when any guarantee changes, or increment `revision`. Set `same_contract` to true on editorial, local, imports and renew receipts only after substantive verification. Direct consumers must still recheck a changed proof. By default the change propagates through all declared dependencies.

**Optional stopping point.** To stop after a consumer has rechecked an import, record the exact incoming and outgoing promises in the existing graph. Each is a distinct, nonempty string. In a chain P to Q to R, P exports an estimate. The proof of Q declares its use, for example

```json
{"id":"main","depends_on":["P"],"consumes":{"P":["C independent of n, n >= 8"]},"evidence":["q.md"]}
```

Q exports the specific bound relied on by R. The proof of R names that export in consumes. A local edit in P must be reviewed at P and then at Q. R can keep its review only if Q has a single proof, that proof names exports of every parent, and its own evidence, dependency list, uses, consumes, audit and direct parent contracts remain unchanged. A change to Q's own proof still reaches R. Other branches without a named boundary keep propagating. Multiple routes remain available, with conservative propagation across route changes.

**Receipt.** For each named export and use, `propose` generates a `checks` entry. Supply the proof evidence path in `file`, an exact excerpt from that proof in `quote` and the mathematical reason in `why`. With `parts`, cite a selected unit. For example, a check on Q's use of P might contain

```json
{"P:C independent of n, n >= 8":{"file":"q.md","quote":"For n >= 8 use the same C in every summand.","why":"A common constant can be factored out of the sum."}}
```

Check signs, constants, regimes, quantifier and limit order, uniformity and hidden hypotheses during review (`propose`/`sign` verifies excerpt membership and input digests). If a promised guarantee changes or is missing, repair the graph or reopen the result.

Use a separate file per proof unit or select exact blocks with `"parts":{"proof.md":["A"]}` on a proof listing that file. Delimit blocks with `<!-- oik:unit A -->` and `<!-- oik:end -->` on separate lines. All unmarked context and markers are shared. Declare every used block and dependency explicitly.

**History.** Optional graph-level `relations` entries have `from`, `to`, `kind` and `reason`. Check these cross-references manually. Use `strengthens`, `specializes`, `alternative_proof`, `removes_assumption` (include `premise`), `supersedes_method` or `independent_of`. Absence of a path never proves independence. Relations confer no logical support.
