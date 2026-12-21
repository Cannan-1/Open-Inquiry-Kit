# Review of the routing comparison

**SELF-CHECK (no independent context)**

The review inputs and cost record are in `aggregate.md`. The same author saw the candidate before both passes. All checks below are by hand. No new records, simulations, numerical runs or separate reviewers were used.

## Pass A. Nonblind rederivation

Let b be the number of failures in B. It can be any integer from 0 to 40 inclusive. The other 45 − b failures all fit in A because their count ranges from 5 to 45. Placing them there uses 45 failures in total and leaves 55 successes. With each step up in b, B loses one success and A gains one. Therefore

D = B's failure rate − A's failure rate = b/40 − (45 − b)/60 = (b − 18)/24.

So the range is −18/24 to 22/24 with no missing multiples of 1/24. Equality occurs for b = 18 alone. At b = 17, 18, 19 the respective success counts in A are 32, 33, 34. They give A lower, equal and higher rates. Comparing B's failure count to 18 thus gives the same three answers as comparing A's successes to 33. Three signs call for at least three distinct results. For each of those three near-tie examples both outcomes occur in both teams, so none of these messages forces the outcome of a specified request.

## Pass B. Objections and resolutions

| Question | Resolution | Affects |
| --- | --- | --- |
| Could a valid integer be excluded because of assignment restrictions? | The only restrictions supplied are the two fixed group sizes, no duplication and a binary outcome total. Selecting subsets of the required sizes satisfies them, even for fixed team memberships. | L, Q, C, R, P |
| Is an interval of real differences adequate? | One exchange alters D by 1/60 + 1/40 = 1/24. Both endpoints occur, and fractional steps would require fractional requests. | L |
| Might the comparison be reversed or mis-scaled? | At x = 32, cross-products give 32 × 40 = 1280 below 23 × 60 = 1380. At x = 34, 1360 exceeds 1260. The difference is ±100/2400. At the tie each observed rate is 55%. | L, Q, C, R |
| Does fitting a common probability exclude any witness? | The 55 pooled successes and 45 failures are identical in all three. A shared fitted rate places no equality constraint on the realized rates. | Q, C |
| Is yes/no enough? | A binary report can separate the colleague's weak inequality from its complement, but cannot distinguish all three feasible signs. Every full-sign report must separate every opposite-sign or tie pair. | R |
| Could an aggregate still expose individual records? | An exact count can force B's outcomes at extremes. The three-category report allows a mixed-outcome table in each category. Permuting within either team can change any chosen individual's outcome while preserving the message. This is a logical claim with no outside outcome information. A tie reveals aggregate counts. | P |
| Does the result identify the actual sign or support causal conclusions? | Distinct signs are observationally indistinguishable under the supplied totals. No hypothetical report was received. No assignment effects or population probabilities were evaluated. | Q, C, R |

No unresolved objection. The constructions establish the result directly. No fresh-context audit was performed.
