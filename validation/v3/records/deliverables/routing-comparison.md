# Which support team had the higher success rate?

## Abstract

The archive records 55 successes across 100 requests. Those totals allow **A to lead, B to lead, or a tie**. There are exactly 41 possible differences between the teams’ success rates. One extra report would settle the comparison by saying whether A recorded fewer than 33 successes, exactly 33, or more than 33.

## Introduction

A handled 60 requests and B handled 40. Fitting the overall 55% success rate to both teams gives 33 expected successes for A and 22 for B. The archive does not say how the 55 successes actually split. Can we still conclude that A did at least as well as B?

## Result

No. Each row below fits every reported total.

| A successes out of 60 | B successes out of 40 | Higher rate |
| ---: | ---: | :--- |
| 32 | 23 | B |
| 33 | 22 | Tie |
| 34 | 21 | A |

Let *x* be A’s success count. B can account for at most 40 of the 55 successes, so A must have at least 15. A can have at most 55. Every integer in between works, including both endpoints. Assign *x* successes to A and the remaining 55 − *x* to B. Each team has enough requests, and all remaining requests are failures.

Subtracting B’s rate from A’s gives

**A’s rate − B’s rate = *x*/60 − (55 − *x*)/40 = (*x* − 33)/24.**

The exact differences run from −18/24 to +22/24 in steps of 1/24. That gives 41 distinct possibilities, each about 4.17 percentage points apart.

## Discussion

An exact count for A would recover both rates. At either endpoint, though, it would also reveal that every B request succeeded or every B request failed. For the comparison alone, a records custodian could report just **below 33, equal to 33, or above 33**. Asking whether A reached 33 would test the colleague’s claim, but a positive answer would leave a tie and an A lead indistinguishable. Any report that always settles the full comparison needs at least three possible answers.

Each answer allows one of the mixed-outcome examples above. Within either team, swapping a success and a failure preserves that answer. With only these totals and the report, no individual request’s outcome is certain.

## Conclusion

The available totals cannot establish that A did at least as well as B. The three-way report would settle the ranking for these 100 requests. No such report is available.

*Source and review. The inputs are the totals in `problem-card.md`. This derivation was self-checked without an independent reviewer.*
