# Resource comparison after Q

Checkpoint 2 preserves the main result. The remaining practical uncertainty is whether unknown bias prevents exact sampling even with more reads, or whether any exact rule could keep its average cost uniformly bounded. Compare the forced waiting from H with a pair construction. Limit the work to these two elementary calculations. If successful they settle both distinctions. A failed construction would leave its alternative open and would not alter Q.

Retain all source and algorithm assumptions, replacing the cap only in this comparison by termination with probability one at every p. Fix p in (0,1) and write q = 1 − p.

**L. Necessary mean.** For every such exactly fair rule, H implies P_p(T > 0) = 1 and P_p(T > n) ≥ p^n + q^n for n ≥ 1, because the two constant prefixes are disjoint. For integer-valued T, adding the indicators of T > n for n = 0 through m − 1 gives min(T,m). Taking expectations and letting m increase therefore gives the tail sum for the mean, allowing infinity. Hence

    E_p T ≥ 1 + p/q + q/p = 1/(pq) − 1.

In particular, as p tends to zero through positive values the mean cannot stay uniformly bounded.

**R. Attainable mean.** Read disjoint pairs until 01 or 10, returning 0 or 1 respectively. Set r = p² + q² = 1 − 2pq. Independence gives P_p(first k pairs tie) = r^k, positive at every finite k and tending to zero. Thus the pair count K is finite almost surely with no worst-case bound. Either output has probability sum over j ≥ 0 of r^j pq = pq/(1 − r) = 1/2. Summing the tails r^k for k ≥ 0 gives E_p(2K) = 2/(1 − r) = 1/(pq).

The attainable mean exceeds the necessary lower bound by one bit. This does not identify the optimum. L depends on H. R uses independence of disjoint pairs. Both use the indicator sum and geometric series. Neither is needed for Q.
