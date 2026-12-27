# Rebuild the Guides and Research Example

The [English](USER_GUIDE.pdf) and [Chinese](开放问题研究使用指南.pdf) guides walk through framing, discovery, combining partial arguments, scientific writing and project recovery. The [research example](写作示例.pdf) pairs a three-page mathematical physics article with a fourth page analyzing the editorial choices behind its abstract, introduction, discussion, and conclusion. All three documents use the [shared discussion-paper layout](../skills/open-inquiry/references/pdf.md) bundled with the skill.

For the 3.2 project commands see [long investigations and review in Chinese](长任务与复核.md), [proof routes](../skills/open-inquiry/references/routes.md) and [frozen reviews](../skills/open-inquiry/references/review.md).

## Optional Publishing Environment

The installer, checkpoint journal, and claim tracker require only the Python 3.10+ standard library. Rebuilding PDFs uses:

- Python 3.10+ with `reportlab`, `pypdf`, and `numpy` (plus `pypdfium2` for `--check` visual page comparison).
- Node.js with `playwright` and `katex`, plus a local Chrome or Chromium browser (executed offline on local files; Windows defaults to the Chrome channel, or set `OIK_BROWSER=chromium`).
- Calibri, DengXian (regular and bold), Calibri Italic, and Consolas fonts available to the browser, plus `calibri.ttf` and `Deng.ttf` for the footer (configurable via `OIK_FONT_DIR`; see [pdf.md](../skills/open-inquiry/references/pdf.md)).

To install dependencies into a local publishing environment (keep `node_modules` outside the release archive when repackaging):

```bash
python -m pip install reportlab pypdf numpy pypdfium2
npm install --no-save --package-lock=false playwright katex
npx playwright install chromium
```

## Build & Verify

Run from the extracted kit root:

```bash
python guide/build.py
python guide/build.py --check
python guide/build_writing.py --check
```

- `guide/build.py` recomputes `correlation.svg` from [`validation/transfer/inquiry/first-check-output.json`](../validation/transfer/inquiry/first-check-output.json) via [`figure.py`](figure.py) and renders all three PDFs.
- `guide/build.py --check` rebuilds in a temporary directory and checks US Letter page dimensions, four pages and four outline bookmarks per document, embedded fonts, extracted text, footers, figure source equality, and 108 dpi page-by-page rendering match.
- `guide/build_writing.py --check` verifies the Chinese research example alone. The legacy `guide/build_tex.py` entry point delegates to the same builder.

For your own local Markdown manuscripts or Option C literature-positioning dossiers, invoke [`skills/open-inquiry/scripts/render_pdf.py`](../skills/open-inquiry/scripts/render_pdf.py) directly (see [`profiles/Positioning.md`](../skills/open-inquiry/profiles/Positioning.md)); for Option B journal or arXiv LaTeX papers, follow [`skills/open-inquiry/profiles/Letter.md`](../skills/open-inquiry/profiles/Letter.md).
