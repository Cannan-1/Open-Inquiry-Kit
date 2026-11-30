# Exact completion

**Claim (proved).** For every integer n ≥ 4, the attainable gaps are (0, M_n], where M_n = 4 sin²(π/n). All-one rates are the unique maximizer. Each n has infimum zero, and every gap in the stated interval occurs in the positive two-cut family below. Since the rates may be chosen independently at each size, any sequence of gaps in these intervals can occur. In particular the positive uniform lower bound on n² times the gap suggested by the homogeneous pilot is false over all admissible profiles. The homogeneous law and the universal upper bound both hold. The ordinary relaxation time takes precisely the values [1/M_n, ∞).

## Positivity, lower endpoint and attainment

Use the Euclidean inner product. The factor 1/n from the uniform stationary measure cancels from the Rayleigh quotient. Writing H = −L gives the energy ⟨f,Hf⟩ = Σ_j a_j|f_{j+1}−f_j|², so positivity of every edge and connectedness imply that only constants have zero energy. On the mean-zero unit sphere the continuous energy therefore has a strictly positive minimum λ.

For k = floor(n/2) and ℓ = n−k, set both boundaries of the k-site block to ε ∈ (0,1] and all other edges to (n−2ε)/(n−2). Their sum is n, including for odd n. Set f=1/k on the block and f=−1/ℓ outside. Its sum is zero and its squared norm is n/(kℓ). The only nonzero differences cross the two boundaries and each has squared magnitude (n/(kℓ))². Thus λ ≤ 2ε n/(kℓ). At fixed n this goes to zero as ε decreases to zero through positive values. The boundary profile at ε=0 consists of two disconnected path components, but its only role is to visualize the limiting bottleneck. Positive profiles cannot have a zero gap.

The estimate is analytic and subsumes the recovered n=8 exact bound at ε=1/100. Its measured gap, residual and exact comparator remain distinct evidence in first-check-output.json. A single recovered numerical point leaves arbitrary positive scaled lower constants untested. The limit just proved excludes all such constants.

For all rates a,b, the Rayleigh minima on the common mean-zero unit sphere satisfy |λ(a)−λ(b)| ≤ 4 max_j |a_j−b_j|, since Σ |f_{j+1}−f_j|² ≤ 4Σ |f_j|². The chosen family has homogeneous rates at ε=1 and tends in gap to zero at the other end. It crosses every strictly intermediate value by continuity. The proof needs no monotonicity or eigenvalue simplicity.

## Fourier upper endpoint and equality

Set θ=2π/n, z=exp(iθ) and f_j=z^j. The vector has zero mean and ∥f∥²=n. Allowing complex trials leaves the minimum unchanged since the energy and squared norm split across real and imaginary parts. The quotient is |z−1|² Σ_j a_j/n = M_n. The homogeneous matrix is diagonal in the discrete Fourier basis with eigenvalues 4 sin²(π m/n), m=0,…,n−1. Its gap is M_n.

If λ=M_n, equality in the complex Rayleigh principle implies Hf=M_n f: on the mean-zero space H−λI is positive semidefinite, so a zero quadratic form puts f in its kernel. Dividing the component equation by f_j gives
`a_j(1−z)+a_(j−1)(1−z^(-1))=M_n`.
Its imaginary part is (a_(j−1)−a_j) sin θ = 0. For all n≥4, including n=4, sin θ is nonzero. Thus all rates coincide and the fixed mean sets each to one. Control of the quotient on the first Fourier plane alone would leave equality unresolved without the full eigenvector condition.

## Variation with size and ordinary time

Every profile has 0 < n²λ ≤ 4 n² sin²(π/n) < 4π². At each n the scaled gap can be as small as desired, so no positive size-independent lower constant is available even after restricting to arbitrarily large n. The homogeneous sequence attains the envelope, which rises from 32 at n=4 and converges to 4π². This follows from the strict decrease of sin x/x on (0,π/4] and its limit 1 at zero. Along the homogeneous sequence alone there is a two-sided scaled law, 32 ≤ n²λ < 4π². The three pilot rows describe that sequence, and their values agree with the exact formula to their recorded precision. For a sequence with λ=o(n⁻²), for example, use ε=n⁻² in the two-cut bound. The attained intervals also realize sequences decaying arbitrarily quickly among positive values below the envelope.

A mean-zero slow eigenmode decays as exp(−λt). Its e-folding time in ordinary elapsed time is τ=1/λ. Rate one per time unit makes the shortest possible time 1/M_n time units, attained uniquely by all-one rates, and there is no finite upper endpoint. The fastest admissible long-time relaxation time grows as n²/(4π²). All admissible τ satisfy τ>n²/(4π²) time units, and no finite uniform upper bound on τ/n² exists. At fixed time units, physically multiplying all rates by r multiplies λ by r and divides τ by r. Merely expressing the same duration in different units changes its numerical value. A uniform four-site ring with rates 1/s has τ = 0.5 s = 1/120 min.

## Local checks and limits of the evidence

- Direct even/odd normalization: the constant values 1/k and −1/ℓ give k/k−ℓ/ℓ=0, and k⁻¹+ℓ⁻¹=n/(kℓ). The two cyclic boundaries are distinct and assigning ε leaves n−2 internal edges with strictly positive compensating rate.
- Independent upper-bound reconstruction: the real cosine and sine first-mode vectors have squared norms n/2. The sum of their squared edge increments is constant, equal to M_n. Their Rayleigh quotients therefore average M_n, so the lesser one bounds λ from above. If λ=M_n both Rayleigh quotients attain the minimum, forcing both vectors to be eigenvectors. This reconstructs the use of the complex equality equation.
- Exceptional-size check without diagonalizing a new numerical profile: for n=4 take cosine (1,0,−1,0) and sine (0,1,0,−1). Applying H to the cosine at its entries 1 and 3, where the cosine is zero, forces respectively a_0=a_1 and a_2=a_3 for it to be an eigenvector. Applying H to the sine at entries 0 and 2 forces a_0=a_3 and a_1=a_2. Hence no alternating-rate equality case is missed.
- Negative result preserved: the claimed uniform positive scaled lower bound fails, despite the correct homogeneous trend. Nonattainment of zero and absence of a finite longest relaxation time are consequences of strictly positive connected profiles and the two-cut limit. No numerical sweep or finite extrapolation is used for these claims. The original executor did not contact reviewers. Subsequent independent checks are archived in the kit’s validation/audits directory.
