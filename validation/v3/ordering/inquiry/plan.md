# Frozen verification plan

Use the author's original linear score and multiplicities in problem-card.md. The precise proposed answers and proof are frozen in inquiry/proof.md.

- Bound. Every word of length n has n-1 internal gaps. This is the only upper-bound input.
- Witness. ADACDCABDBCB has exactly three of each A through D and covers all unequal directed pairs except BA. The bound and witness together settle the 12-slot target.
- Extension. For every integer k >= 3 with k-1 copies of each of k distinct labels, the maximum equals k(k-1)-1. This uses the same bound and an induction starting at AB that preserves old gap types and adds both directions for each new-old label pair. It does not rely on a finite test.
- No imported results or data. The author's repeated ABCD is a control for repeated types, not an upper bound.

Use the one reserved verification check, no search. Read the two displayed lines from the actual note. Test length and counts before scoring with consecutive substrings. Compare the gap list literally, then match the entire unequal-pair set minus BA. A count error, a swapped direction, a repeated pair or an extra endpoint gap rejects the witness. Check the repeated-block control and that the addition rule yields the displayed layout. Any failure requires reopening the affected step. No independent context is authorized. Audit all general implications analytically.
