# Frozen extension and review packet

## R. Sufficiency and necessity of a three-way answer

Use the exact count characterization L from `proof.md` and the margins in the original card. If a custodian can count x, the number of successes assigned to A among these records, one additional aggregate report is enough. It can report only which of x < 33, x = 33 or x > 33 holds. Since D = (x − 33)/24, the three possible messages identify the sign for every compatible T. The exact count would also identify D and the full table.

More generally a deterministic report settles the sign exactly when no two compatible tables with the same report have different signs. Necessity follows because the same input to a decoder has only one output. Sufficiency follows by assigning each attainable report its common sign. Since all three signs occur, at least three distinguishable answers are necessary even with the known margins. The threshold report attains that minimum. A yes/no answer to whether x ≥ 33 can settle only the weaker nonnegative comparison in general.

## P. Limits of what this report reveals

Consider only the known totals and the report, allowing even the team memberships to be known, with no other information about individual outcomes. For each message the matching x = 32, 33 or 34 example in `proof.md` has both successes and failures within each team. Any particular request in either team can be made a success or a failure by permuting outcomes within its team while preserving all reported facts. Thus no individual outcome is logically determined for any message. A tie does determine both success counts. The exact count at x = 15 or 55 would expose every B outcome. No broader privacy guarantee is claimed. Neither report is in hand.

## Raw review instructions and dependency list

Self-review only. A separate reviewer is outside the project's authorization. This single context has seen the candidate argument. Cost to date is analytical only, with no numerical jobs or independent verification used.

- Pass A input consists of `problem-card.md`, the definitions of T and D in `proof.md`, and the question whether a unique sign follows, together with the task of characterizing all differences and testing a disclosure-limited release. Reconstruct from the counts using another variable. This is a nonblind reconstruction.
- Pass B input consists of those files plus the whole proofs in `proof.md` and this file. Attack the sign, endpoints, discreteness, equality, admissibility, fitted-rate step, minimality and individual inference claims.
- L uses only the original margins and arithmetic. Q and C depend on L. R uses L and the three realizations. P uses the feasible tables in L and the particular release defined for R. No imported theorem, numerical certificate or data beyond the card is needed.
