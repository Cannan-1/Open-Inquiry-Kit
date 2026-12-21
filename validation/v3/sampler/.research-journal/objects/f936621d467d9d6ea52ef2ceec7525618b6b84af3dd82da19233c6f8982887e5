# Exact target and proposed proof

The original wording is in problem-card.md. A read returns a fresh independent Bernoulli(p) bit, with p fixed for a run. The deterministic rule A cannot inspect p or use auxiliary randomness. Write T for its number of reads before emitting its bit Y, with T infinite if no bit is emitted.

**Q.** There exist a single A and a finite integer N ≥ 0 such that T ≤ N on every stream and, for every p in (0,1), P_p(Y = 0) = P_p(Y = 1) = 1/2.

**Negation.** For every A and finite N, either A fails to emit a bit by N on some stream or there is an admissible p at which an output probability differs from 1/2.

**H.** Any A emitting an exactly fair bit for every p must see both symbols before emitting. This uses only the deterministic prefix rule and the elementary bound that a union has probability at most the sum of the individual probabilities. It does not assume a worst-case cap.

An output before any read is constant. If the program ever emits b after n ≥ 1 zeros and no ones, every stream starting with n zeros gets that same output. Indeed, every choice to continue or stop up through the nth read is identical on that event. At p = 1/(4n), the probability of any one among n bits is at most np = 1/4, so the event has probability at least 3/4. This violates fairness. Interchanging symbols and taking p = 1 − 1/(4n) excludes an output after only ones.

**H implies the negation of Q.** A rule satisfying the proposed cap would have to emit even on an all-zero prefix of length N. For positive N this prefix has positive probability (1 − p)^N at every admissible p. Its continuations cannot be dismissed as a null event. For N = 0 the output is constant by determinism.

The failed two-bit tie rule does not establish impossibility for other procedures. H excludes all adaptive rules at once. No external theorem, simulation or numerical certificate is used.
