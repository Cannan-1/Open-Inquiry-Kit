# User Guide Sources & Deterministic PDF Build

- **English (Default)**: [USER_GUIDE.pdf](USER_GUIDE.pdf) · [USER_GUIDE.md](USER_GUIDE.md)
- **Chinese (中文)**: [开放问题研究使用指南.pdf](开放问题研究使用指南.pdf) · [开放问题研究使用指南.md](开放问题研究使用指南.md)

## Single-Source Markdown to PDF Pipeline

Both guides are maintained directly in Markdown and compiled deterministically into PDF via `guide/build.py` (DOCX exports were removed in v2.1.0 to avoid Word pagination/rendering inconsistencies):

- `source/layout-en.tex`: XeLaTeX layout for `USER_GUIDE.pdf`.
- `source/layout.tex`: XeLaTeX / `ctexart` layout for `开放问题研究使用指南.pdf`.

## Rebuild & Verify

Requires Python 3.10+, Pandoc 3.x, XeLaTeX (`ctex`, `titlesec`, `titling`, `setspace`, `fvextra`, `booktabs`), `Noto Sans CJK SC`, `DejaVu Sans Mono`, and Poppler (`pdftotext`, `pdffonts`).

From the repository root:

```bash
# Rebuild both English and Chinese PDFs
python3 guide/build.py

# Verify deterministic byte-for-byte PDF match, embedded fonts, and extracted text
python3 guide/build.py --check
```

> Running the `$open-inquiry` skill for research requires **only** Python 3.10+—Pandoc and LaTeX are only needed if you rebuild these PDF guides.
