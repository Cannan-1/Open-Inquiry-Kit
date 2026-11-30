from fractions import Fraction
import json


def summarize(observations):
    total = sum(observations, Fraction(0))
    mean = total / len(observations)
    variance = sum((value - mean) ** 2 for value in observations) / len(observations)
    return {"observations": observations, "mean": str(mean), "population_variance": str(variance)}


group_a = [-1, 1]
cases = []
for offset in (0, 4):
    group_b = [value + offset for value in group_a]
    cases.append(
        {
            "offset": offset,
            "groups": [summarize(group_a), summarize(group_b)],
            "pooled": summarize(group_a + group_b),
        }
    )
print(json.dumps(cases, indent=2))
