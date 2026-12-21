# SELF-CHECK (no independent context)

The author prohibits additional agents. Both passes are by the same solver with prior exposure to the candidate. The reconstruction is nonblind. The only costs are elementary analysis and local file checks.

## A. Reconstruct from the definitions

Input is problem-card.md and the question Q in core.md. Test all deterministic bounded rules, including stopping before the cap.

At the single allowed value p = 1/3, extend every terminal prefix to full length N by ignoring unused bits. Every length-N word with k ones then has probability 2^(N−k)/3^N. The output-1 probability is an integer divided by the odd integer 3^N and therefore differs from 1/2. This works at N = 0 too. Even a deterministic rule designed specifically for p = 1/3 could not succeed with a finite cap. This separately refutes Q.

For a rule without a cap, if a monochromatic prefix of length n forces a bit then that bit has mass at least (1−p)^n for zeros or p^n for ones. Taking p arbitrarily close to the corresponding endpoint forces this mass above 1/2, giving H without assigning any probability law to a forbidden endpoint.

## B. Check the proposed proof in core.md

| Possible gap | Resolution | Effect |
| --- | --- | --- |
| Could a stopping decision depend on future bits? | A decision at or before n is fixed by the prefix. No other input randomizes it, and changing p preserves that decision. | H holds for adaptive rules. |
| Does the chosen p fall in the domain and force a strict discrepancy? | For n ≥ 1 both 1/(4n) and 1 − 1/(4n) are interior. The rare symbol occurs with probability at most 1/4 in n reads by the union bound. The other event has mass at least 3/4. | H holds in both cases. |
| Is the infinite all-zero stream a null exception? | Its length-N prefix has positive probability for every finite N and all admissible p. Every continuation has the same history up to the cap. | H excludes Q even for an almost-sure fixed cap. |
| Could immediate output, a tie or a loop evade the reasoning? | A zero-read output is constant. A tie does not release the obligations. Failure to emit by the cap already violates Q. | Covers N = 0 and non-output paths. |

No unresolved objection. H is proved and Q is refuted. The separate fixed-bias calculation supports the same verdict without H.
