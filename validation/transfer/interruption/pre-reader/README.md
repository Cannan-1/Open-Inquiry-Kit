# Weighted-ring inquiry

`report.pdf` is the standalone report. Edit `report.tex` for the text and `figure.py` for the figure. The figure uses the exact formula, the supplied `../pilot.csv`, and the already recorded `../inquiry/first-check-output.json` (both preserved one level up in `validation/transfer/`). It does not solve any additional rate profile.

## Rebuild locally

The build uses Python 3, Matplotlib and pdfLaTeX (TeX Live with Latin Modern, geometry, AMS math, graphics, microtype and xcolor). Poppler's `pdfinfo` and `pdftotext` are optional inspection tools. Run from the project root with the installed tools:

```sh
mkdir -p inquiry/build/mpl
MPLCONFIGDIR="$PWD/inquiry/build/mpl" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 figure.py
export SOURCE_DATE_EPOCH=1796007600 FORCE_SOURCE_DATE=1
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=inquiry/build report.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=inquiry/build report.tex
cp inquiry/build/report.pdf report.pdf
pdfinfo report.pdf
pdftotext -layout report.pdf inquiry/build/report.txt
sha256sum -c SHA256SUMS
```

The fixed source epoch makes the build metadata reproducible. A different TeX or Matplotlib version may produce different PDF bytes. For the report's primary result, reproduce the two analytic witnesses directly from the displayed formulas.

## Preserved evidence

This directory ships the reader-facing report subset (`report.pdf`, `report.tex`, `figure.py`, `gap-envelope.pdf`). The underlying evidence is preserved one level up in `validation/transfer/` and is referenced here as `../…`:

- `../problem-card.md`, `../UPDATE.md` and `../pilot.csv` contain the original question, the later ordinary-time amendment and the supplied homogeneous observations.
- `../inquiry/first-check-plan.md`, `../inquiry/first-check.py`, `../inquiry/first-check-output.json` and `../inquiry/first-check-result.md` preserve the pre-interruption plan, test implementation, full recorded eigensolver output and exact Rayleigh check. The historical invocation and exit status are listed in the result note. The report rebuild consumes those recorded data and leaves the original experiment untouched.
- `../inquiry/recovery.md` records the verified recovery and carried balance. `../inquiry/proof.md` gives the general proof, the failed extrapolation from the pilot to all profiles and analytic checks for odd blocks and the four-site equality case.
- `../inquiry/delivery.md` records visual and reproducibility checks and scope. The journal can be verified from the root with `python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify`.

One historical exploratory rate profile was spent. Five slots remain in the original allocation, including two reserved for checking.
