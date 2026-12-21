"""Verify the concrete layout and its displayed pairs using only the standard library."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import re


def require(test, message):
    if not test:
        raise ValueError(message)


def gaps(row):
    return [row[i:i+2] for i in range(len(row)-1)]


note = Path(__file__).resolve().parents[1] / "deliverables" / "adjacent-labels.md"
lines = re.findall(r"^`([A-D ]+)`$", note.read_text(encoding="utf-8"), re.MULTILINE)
require(len(lines) == 2, "Expected one layout and one list of gaps")
letters, reported = (line.split() for line in lines)
row = "".join(letters)
labels = "ABCD"
require(len(letters) == len(row) == 12, "Expected twelve single-letter slots")
require(Counter(letters) == Counter({x: 3 for x in labels}), "Wrong multiplicities")
print("Counts", *[f"{x}={row.count(x)}" for x in labels])
actual = gaps(row)
possible = {"".join(pair) for pair in permutations(labels, 2)}
require(actual == reported, "Displayed list disagrees with the row")
require(len(actual) == len(set(actual)) == 11, "Gap count or distinctness failure")
require(set(actual) == possible - {"BA"}, "Unexpected set of ordered pairs")
print("Gaps", *actual)
print("Distinct unequal pairs", len(set(actual)), "| Missing", *sorted(possible - set(actual)))
control = set(gaps(labels * 3))
require(control == {"AB", "BC", "CD", "DA"}, "Unexpected control")
print("Repeated ABCD", *sorted(control))
built = "AB"
for z in labels[2:]:
    built = "".join(x + z + x if i == built.index(x) else x for i, x in enumerate(built))
    print("After adding", z, built)
require(built == row, "Construction and displayed layout disagree")
print("PASS")
