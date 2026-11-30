For every fixed \(n\ge4\), the attainable relaxation rates are exactly
\[
(0,M_n],\qquad M_n=4\sin^2(\pi/n).
\]
The upper endpoint occurs only when every rate is one. The infimum is zero.

Write \(H=-L\). Its gap is the minimum Rayleigh quotient over mean-zero vectors, with numerator \(\sum_i a_i|f_{i+1}-f_i|^2\) and denominator \(\sum_i|f_i|^2\). For \(z_i=e^{2\pi\mathrm{i}i/n}\), the quotient is \(M_n\) because \(\sum_i a_i=n\). Equality forces \(Hz=M_nz\). The imaginary part of \((Hz)_i/z_i\) is \((a_{i-1}-a_i)\sin(2\pi/n)\), so all rates coincide. For unit rates, Fourier diagonalization gives eigenvalues \(4\sin^2(\pi k/n)\), confirming attainment.

Give the two edges incident to one site rate \(\varepsilon\) and each remaining edge rate \((n-2\varepsilon)/(n-2)\). The centered indicator of that site gives \(g\le 2\varepsilon n/(n-1)\). Positive rates ensure \(g>0\), and continuity along the segment from this profile to unit rates gives every intermediate value. As a boundary check, sending just one edge rate to zero at fixed \(n\), with all others converging to positive rates, leaves a connected path. Its gap stays positive because zero energy still forces the vector to be constant.

Across all sizes, the raw range is \((0,2]\), with \(2\) attained only by the unit-rate four-site ring. The range of \(n^2g\) is \((0,4\pi^2)\), since \(n^2M_n<4\pi^2\) and \(n^2M_n\to4\pi^2\). Along sequences with \(n\to\infty\), **every limit in \([0,4\pi^2]\)** is attainable. Use \(\varepsilon=n^{-3}\) for zero, unit rates for \(4\pi^2\), and the fixed-size interval to realize any interior target exactly for all sufficiently large \(n\).

The three pilot values agree with \(M_n\) to their reported precision. They sample the maximizing profiles, while the two-edge construction rules out a universal positive lower bound on \(n^2g\).