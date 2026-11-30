# Exact pooled population variance

Two equal-sized finite groups of real observations with within-group population variance 1 can have any pooled population variance in [1, infinity). Equality at 1 holds exactly when the two group means coincide.

If the group means are a and b, the pooled mean is m = (a+b)/2. Within either group, expand each squared difference from m as (x - group mean)^2 + 2(x - group mean)(group mean - m) + (group mean - m)^2. The middle term averages to zero. Averaging the two conditional averages with weight 1/2 gives

    V = 1 + ( (a - m)^2 + (b - m)^2 )/2 = 1 + (a-b)^2/4.

For arbitrary t >= 1, take A = [-1,1], B = [-1+d,1+d], with d = 2 sqrt(t-1). Both groups retain their allowed variance and the pooled variance is exactly t. If a common feasible size N >= 2 is fixed, choose A as [-sqrt(N/2), sqrt(N/2), 0, ..., 0] of length N and translate by d to obtain B. No finite maximum exists because the family allows arbitrarily large d. Every admissible finite set has a finite variance.

The exact probe recomputed from the observations, giving per-group variances (1,1) in both cases and pooled variances 1 at d = 0 and 5 at d = 4. The probe checks the effect of moving a group, while the algebra gives the bound and all attainable values. See probe.py, probe-output.json and probe-environment.txt.
