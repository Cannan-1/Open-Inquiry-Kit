# SELF-CHECK (no independent context)

The same solver had seen the proof. Inputs for the first pass were the question in problem-card.md, assumption H in core.md and the target statements L and R in cost.md. The second pass checked the full calculation and the reader's note. Neither pass was independent.

## A. Reconstruction

Condition on the first bit. The first 0 starts a further wait for a 1 whose mean is 1/p by the series 1 + q + q² + ... . The first 1 starts a wait of mean 1/q by symmetry. Averaging, observing both takes 1 + q/p + p/q reads in expectation. This gives L directly from H.

For R, reaching another pair after k tries requires k ties in a row. Since the tie probability r lies strictly between zero and one, indefinite retries have probability zero. Pair histories yielding 0 on a given pair are in a probability-preserving bijection with histories yielding 1 there by swapping its two symbols. The probability of using at least j pairs is r^(j−1) for j ≥ 1, so the mean number of reads is twice the sum of that geometric series.

## B. Objection ledger

| Check | Resolution |
| --- | --- |
| Could the two constant-prefix events overlap? | At n = 0 they coincide. L counts that event once. At n ≥ 1 the events are disjoint. |
| Might the expected read count be infinite? | Finite sums for the truncated count increase to its mean, possibly infinity, so the lower bound remains valid. |
| Is the algebra off by one? | Multiplying 1 + q/p + p/q by pq gives pq + q² + p² = 1 − pq. At p = 1/2 the lower bound is 3 and the pair rule uses 4 in expectation. No optimality claim follows. |
| Could a tie sequence break independence? | The fixed partition into pairs uses disjoint independent bits. Conditioning on earlier ties leaves the next pair's probabilities unchanged. |
| Is almost-sure termination enough for the original criterion? | No. For every finite k the probability of k ties is positive. R demonstrates precisely what relaxing the cap achieves. |

## Reader check

The rendered Markdown identifies the cap in the opening, uses the all-zero prefix to explain H and Q, and labels the pair rule as a comparison without a cap. Its mean and the lower bound are distinguished. The conditional calculation for L in the note agrees with the tail calculation in cost.md. All equations and headings are legible. No objections remain. No new resources, external review or simulations were used.
