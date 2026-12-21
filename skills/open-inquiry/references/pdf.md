# Publishing Layouts & Local PDF Renderer

Match the PDF build path to the requested deliverable option:

- **Option A — Discussion-paper & report layout (default for local Markdown deliverables)**: Use the built-in single-column discussion design below for research notes, technical reports, reading drafts, guides, reviews, and appendices in any language.
- **Option B — Journal, arXiv & custom LaTeX layouts**: When the author requests a journal template (such as REVTeX via [Letter profile](../profiles/Letter.md)), conference class, or custom `.tex` workflow, typeset directly in that template while keeping the same legibility, column-width figure inspection, and clean-rebuild checks.
- **Option C — Literature positioning & novelty dossier PDF**: Follow [Positioning profile](../profiles/Positioning.md) and render by default with the single-column discussion layout below (or as a LaTeX companion dossier alongside Option B). Place explicit `<!-- page -->` breaks around wide comparison tables (`Prior-Art Matrix`, `Precedent-vs-New Audit Table`, `Primary Source Ledger`) so every column stays comfortably readable within the `496.8 pt` text measure.

Always keep editable manuscript sources and figure scripts alongside compiled PDFs, and match length naturally to the argument.

---

## Option A & Option C: Discussion-Paper Layout Specification

The bundled [stylesheet](../assets/discussion.css) defines the single-column design:
- **Page geometry**: US Letter (`612 × 792 pt`), `57.6 pt` left/right margins (`496.8 pt` text measure), first line box starting `53 pt` from the top.
- **Typography**: DengXian for Chinese, Calibri for Latin text, `10.75 pt` body on `16.9 pt` leading (`16.15 pt` on compact `tight` pages), black on white, justified prose (`left`-aligned in English), constant body type size throughout.
- **Title & hierarchy**: Page 1 opens with a `23.6 pt` regular title, optional `12 pt` italic subtitle (`*...*`), and optional `10.3 pt` provenance/attribution note (`> ...`), then begins the argument immediately. Use bold `15.3 pt` `##` headings and `12.9 pt` `###` subheadings (numbered where helpful; omitted in very short notes).
- **Footer**: Clear top margin; bottom-right footer carrying the short title, vertical separator `|`, and page number on a `38.4 pt` baseline.
- **Equations, tables & figures**: Center display math with parenthesized reference numbers flush right (`\tag{1}`) and symbol definitions nearby. Fit tables within the text measure using thin rules. Keep each figure together with its 3-part caption ([writing](writing.md)) and use restrained color accents only where they clarify data series.

---

## Preparing Local Markdown Sources

Use [render_pdf.py](../scripts/render_pdf.py) with its companion [discussion.cjs](../scripts/discussion.cjs) for local UTF-8 Markdown:

- Separate blocks with a blank line. Begin line 1 with `# Title`. Optional `*Subtitle*` and `> Attribution` blocks may follow.
- Supported inline/block syntax: bold (`**...**`), inline code, fenced code blocks, pipe tables, `- ` lists, and standard Markdown images referencing a local `.svg`, `.png`, or `.jpg` file under the manuscript directory (using the alt text as the figure caption).
- Math: `$...$` inline and standalone `$$...$$` display blocks; append `\tag{1}` at the end of a display block to place `(1)` flush right.
- Pagination: Insert `<!-- page -->` on its own line to start a new page, or `<!-- page tight -->` for slightly tighter vertical spacing. Keep headings attached to their following paragraph and equations attached to their explanatory sentence. If a page overflows, move a coherent block to the next page rather than shrinking type.

---

## Rendering & Verification Commands

The local renderer uses Python 3.10+ (`pypdf`, `reportlab`), Node.js (`playwright`, `katex`), a Chromium/Chrome browser, and the Calibri / DengXian fonts. Keep `node_modules` in the project root or expose them via `NODE_PATH`.

```bash
python3 .agents/skills/open-inquiry/scripts/render_pdf.py paper.md paper.pdf --short "Short title" --lang en
python3 .agents/skills/open-inquiry/scripts/render_pdf.py 稿件.md 稿件.pdf --short "简题" --lang zh-CN
```

Optional environment variables:
- `OIK_BROWSER`: Playwright browser channel (defaults to `chrome` on Windows, `chromium` elsewhere).
- `OIK_FONT_DIR`: Folder containing `calibri.ttf` and `Deng.ttf` for the footer (defaults to `C:/Windows/Fonts`).
- `OIK_KATEX_MODULE` / `OIK_KATEX_DIR`: Local KaTeX module path and distribution folder containing `katex.min.css` and fonts.

Before replacing the destination PDF, `render_pdf.py` automatically verifies vertical/horizontal bounds, equation-number clearance, page count, dimensions, and text extraction. Finish with the page-by-page visual inspection and cold read in [delivery](delivery.md).
