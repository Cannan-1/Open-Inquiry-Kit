"""Plot the exact scaled gap ranges and the four already available observations."""

import csv
import json
from math import pi, sin
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


project = Path(__file__).resolve().parent
with (project / "pilot.csv").open(newline="") as source:
    pilot = [(int(row["n"]), float(row["gap"])) for row in csv.DictReader(source)]
bottleneck = json.loads((project / "inquiry/first-check-output.json").read_text())

sizes = list(range(4, 25))
upper = [4 * (n * sin(pi / n)) ** 2 for n in sizes]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.labelcolor": "#182b3c",
    "xtick.color": "#182b3c",
    "ytick.color": "#182b3c",
    "axes.edgecolor": "#718491",
    "pdf.fonttype": 42,
})
fig, ax = plt.subplots(figsize=(6.65, 2.72), layout="constrained")

ax.vlines(sizes, 0, upper, color="#c9e3e8", lw=7, zorder=1)
ax.scatter(sizes, upper, color="#15566a", s=11, zorder=3,
           label="Sharp upper endpoint")
ax.axhline(4 * pi**2, color="#4e6471", lw=0.9, ls=(0, (4, 3)), zorder=2)
ax.text(24.8, 4 * pi**2 + 0.45, r"$4\pi^2$ (limit)", color="#425561",
        ha="right", va="bottom", fontsize=8)
ax.scatter(sizes, [0] * len(sizes), facecolors="white", edgecolors="#4e6471",
           s=12, linewidths=0.65, zorder=3)
ax.scatter([n for n, gap in pilot], [n**2 * gap for n, gap in pilot],
           facecolors="none", edgecolors="#6b327d", s=67, linewidths=1.3,
           label="Supplied homogeneous pilot", zorder=4)
ax.scatter(bottleneck["n"], bottleneck["scaled_gap"], color="#a04921",
           s=36, marker="D", label="Recorded two-cut profile", zorder=4)
ax.annotate(rf"$n^2\lambda={bottleneck['scaled_gap']:.3f}$", 
            xy=(bottleneck["n"], bottleneck["scaled_gap"]), xytext=(5.6, 9),
            ha="center", fontsize=9, color="#8b3815",
            bbox={"boxstyle":"round,pad=0.18","fc":"white","ec":"none"},
            arrowprops={"arrowstyle":"-", "lw":0.85, "color":"#a04921"})
ax.annotate("Zero is an unattained infimum", xy=(15, 0), xytext=(14.6, 6),
            ha="center", va="bottom", fontsize=8, color="#425561",
            arrowprops={"arrowstyle": "-", "color": "#647983", "lw": 0.75})

ax.set(
    xlim=(3.1, 25.05), ylim=(-1.9, 43.1),
    xlabel=r"Ring size $n$ (sites)",
    ylabel=r"Scaled spectral gap $n^2\lambda$",
    xticks=[4, 6, 8, 12, 16, 20, 24], yticks=[0, 10, 20, 30, 40],
)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#deeaed", linewidth=0.65)
ax.set_axisbelow(True)
ax.legend(loc="lower right", bbox_to_anchor=(0.985, 0.47),
          fontsize=8, facecolor="white", edgecolor="#d8e4e8", framealpha=0.98)

fig.savefig(project / "gap-envelope.pdf", metadata={"CreationDate": None, "ModDate": None})
