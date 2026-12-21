# Why a fair bit can require arbitrarily many reads

**No finite cap works.** Suppose a deterministic program must emit an exactly fair bit for every fixed, unknown bias *p* in (0, 1), using only independent bits from that source.

It must see both symbols before emitting. An immediate output would be constant. If it emits after reading *n* zeros and nothing else, every stream starting with those zeros gives the same output, even if the program chooses when to stop. Take *p* = 1/(4*n*). The probability of seeing any 1 in those *n* positions is at most *np* = 1/4. Hence one output has probability at least 3/4. Exchanging zeros and ones rules out stopping after only ones.

For any positive cap *N*, the first *N* bits can all be zero with positive probability. The program still cannot emit. This contradicts the cap.

## What retrying a tie buys

Without a cap, read fresh pairs. Return 0 on **01**, return 1 on **10**, and retry on **00** or **11**. Write *q* = 1 − *p*. Each unequal pair has probability *pq*. Each new pair ties with probability 1 − 2*pq*. By independence, the chance that the first *k* pairs all tie is this number raised to the power *k*. It stays positive for every finite *k* and tends to zero. Thus the program finishes with probability one, and the two outputs are equally likely at each stopping pair.

The geometric series gives a mean of 1/(2*pq*) pairs, or **1/(*pq*) bits**. Every exact rule must wait for both symbols. After an initial 0, the mean wait for a 1 is 1/*p* more reads. After an initial 1, the mean wait for a 0 is 1/*q*. Including the first read gives a lower bound of 1 + *q*/*p* + *p*/*q* = **1/(*pq*) − 1 bits**. So even the mean cost cannot stay bounded as *p* approaches zero.

*Self-check only. No independent review.*
