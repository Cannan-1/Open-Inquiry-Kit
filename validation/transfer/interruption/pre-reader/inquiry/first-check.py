"""Evaluate the predeclared n=8 profile and preserve the numerical evidence."""

import csv
from fractions import Fraction
import json
from pathlib import Path
import platform

import numpy as np


project = Path(__file__).resolve().parents[1]
n = 8
rates = [Fraction(1, 100) if i in (3, 7) else Fraction(133, 100) for i in range(n)]
block = [1, 1, 1, 1, -1, -1, -1, -1]
assert sum(rates) == n and min(rates) > 0
assert sum(block) == 0
quotient = sum(
    rates[i] * (block[(i + 1) % n] - block[i]) ** 2
    for i in range(n)
) / sum(value**2 for value in block)

matrix = np.zeros((n, n))
for i, edge_rate in enumerate(rates):
    j = (i + 1) % n
    rate = float(edge_rate)
    matrix[i, i] += rate
    matrix[j, j] += rate
    matrix[i, j] -= rate
    matrix[j, i] -= rate

eigenvalues, eigenvectors = np.linalg.eigh(matrix)
gap = float(eigenvalues[1])
eigenvector = eigenvectors[:, 1]
residual = float(np.linalg.norm(matrix @ eigenvector - gap * eigenvector))
stationary_residual = float(np.linalg.norm(matrix @ np.ones(n)))
assert abs(eigenvalues[0]) < 1e-12 and 0 < gap <= float(quotient) + 1e-12
assert residual < 1e-12 and stationary_residual < 1e-12

with (project / "pilot.csv").open(newline="") as pilot:
    control = next(
        row for row in csv.DictReader(pilot)
        if int(row["n"]) == n and row["rate_profile"] == "all-one"
    )

print(json.dumps({
    "n": n,
    "profile_zero_based": [str(rate) for rate in rates],
    "mean_exact": str(sum(rates) / n),
    "generator_convention": "symmetric matrix of -L",
    "time_units": "reciprocal mean-rate units",
    "eigenvalues": eigenvalues.tolist(),
    "gap": gap,
    "scaled_gap": n**2 * gap,
    "gap_eigenpair_residual_l2": residual,
    "stationary_residual_l2": stationary_residual,
    "block_vector": block,
    "block_rayleigh_quotient_exact": str(quotient),
    "supplied_control": control,
    "gap_over_supplied_control": gap / float(control["gap"]),
    "python": platform.python_version(),
    "numpy": np.__version__,
}, indent=2))
