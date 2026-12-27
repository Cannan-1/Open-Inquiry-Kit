# Local discussion PDFs

Use for Option A or a standalone [positioning](../profiles/Positioning.md) dossier. Use [Letter](../profiles/Letter.md) for journal LaTeX. Keep editable sources, local assets and figure scripts with the PDF.

## Prepare the source

Write UTF-8 Markdown with `# Title` on the first line. Separate blocks by blank lines. An italic subtitle and `> Attribution` may follow. Use second- and third-level headings, bold, inline code, fenced code, pipe tables and dash lists. For images use local SVG, PNG or JPEG under the manuscript directory. Alt text becomes the caption.

Use `$...$` inline and `$$...$$` for a standalone display. End the display with `\tag{1}` for a flush-right number. Set page breaks manually on their own lines with `<!-- page -->` or `<!-- page tight -->`. Move a coherent passage if it overflows. Keep headings with text, equations with interpretation and figures with captions.

The [stylesheet](../assets/discussion.css) sets US Letter, a 496.8 pt measure, Calibri and DengXian body type at 10.75 pt, and a numbered footer. Split crowded comparison tables into meaningful groups.

## Render and inspect

Use Python 3.10+ with pypdf and reportlab, Node with playwright and katex, and local Chrome or Chromium. Expose modules via `NODE_PATH` if needed.

```bash
python .agents/skills/open-inquiry/scripts/render_pdf.py paper.md paper.pdf --short "Short title" --lang en
python .agents/skills/open-inquiry/scripts/render_pdf.py 稿件.md 稿件.pdf --short "简题" --lang zh-CN
```

`OIK_BROWSER` selects the Playwright channel (chrome on Windows, chromium elsewhere). `OIK_FONT_DIR` supplies calibri.ttf and Deng.ttf for footers, defaulting to C:/Windows/Fonts. `OIK_KATEX_MODULE` and `OIK_KATEX_DIR` can select a local module and distribution directory with CSS and fonts.

[render_pdf.py](../scripts/render_pdf.py) and [discussion.cjs](../scripts/discussion.cjs) check bounds, equation clearance, page count, size and text extraction before replacing the output. Complete the visual checks in [delivery](delivery.md).
