# Which damage totals do the records allow?

## Scope and inputs

The physical question Q is whether the actual shipment's damaged count D exceeds 15. Its negation is D at most 15. The exact D is also sought. A conclusion from the records alone must hold for every assignment of damage to the 40 uninspected items that satisfies the manifest, keeping all inspected outcomes and item identities fixed.

| Source in paragraph 1 of problem-card.md | Consequence |
| --- | --- |
| Signed inspection record | 8 damaged plus 152 undamaged exhaust the inspected 160. |
| Manifest and the count of unique items | Two disjoint trays of 20 exhaust the remaining 40. The respective damage counts x and y are integers from 0 to 5. |
| Correctness and limits on evidence | The evidence gives no further restriction on either tray count and supplies no probabilities for the allowed outcomes. |

## R. Exact set of possible counts

For every admissible assignment, D = 8 + x + y lies between 8 and 18 inclusive. Conversely, for every integer k from 0 through 10 choose x = min(k, 5) and y = k - x. When k is at most 5, y is zero. Otherwise y is between 1 and 5. Mark that many distinct items in the respective trays as damaged and the others undamaged. Each choice fits within 20 and leaves the inspection record intact. Hence every integer 8 + k in the stated range is attainable.

## N. What the records cannot decide

By R both 15 and 16 are possible. For a direct pair, keep four damaged in the first tray. In the second tray make three damaged in one assignment and four in the other by changing the status of just one unobserved item. Both meet the cap. The retained inputs are identical, so any answer using only those inputs must give the same answer for both. Their true counts and their answers to Q differ. This proves that the records determine neither quantity. It does not decide which assignment occurred.

## C. Information sufficient to decide

For every completion, D > 15 exactly when x + y is at least 8. Thus even a reliable yes or no on this comparison would suffice. The exact D requires distinguishing all remaining possible values of the sum, since adding 8 preserves distinctness. If a single tray count t were known, the other tray could have any count from 0 through 5. For t at most 2, D is at most 15. For t from 3 through 5, zero in the other tray gives D below 15 and five gives D at least 16. So one tray count can rule out an exceedance but can never establish one. No new observation is assumed or sought.
