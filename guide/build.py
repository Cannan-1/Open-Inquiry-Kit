#!/usr/bin/env python3
"""Build and deterministically verify English and Chinese PDF user guides from Markdown."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parent
FORMAT = "gfm+tex_math_dollars"

GUIDES = [
    {
        "id": "en",
        "stem": "USER_GUIDE",
        "layout": ROOT / "source" / "layout-en.tex",
        "ref_heading": "References",
        "pandoc_args": [
            "-V", "documentclass=article",
            "-V", "mainfont=Latin Modern Roman",
            "-V", "monofont=DejaVu Sans Mono",
            "-V", "papersize=a4",
            "-V", "fontsize=10pt",
            "-V", "geometry:top=1.75cm,bottom=1.75cm,left=2.15cm,right=2.15cm",
        ],
        "require_cjk_font": False,
    },
    {
        "id": "zh",
        "stem": "开放问题研究使用指南",
        "layout": ROOT / "source" / "layout.tex",
        "ref_heading": "参考资料",
        "pandoc_args": [
            "-V", "documentclass=ctexart",
            "-V", "CJKmainfont=Noto Sans CJK SC",
            "-V", "monofont=DejaVu Sans Mono",
            "-V", "papersize=a4",
            "-V", "fontsize=11.5pt",
            "-V", "geometry:top=2.0cm,bottom=2.0cm,left=2.3cm,right=2.3cm",
        ],
        "require_cjk_font": True,
    },
]


def run(*command, data=None):
    environment = dict(os.environ, SOURCE_DATE_EPOCH="1795996800", FORCE_SOURCE_DATE="1")
    completed = subprocess.run(
        command,
        input=data,
        cwd=ROOT,
        env=environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode:
        raise RuntimeError(f"{command[0]} failed:\n{completed.stderr.decode(errors='replace')}")
    return completed.stdout


def ast_bytes(ast):
    return json.dumps(ast, ensure_ascii=False).encode("utf-8")


def join_text(value):
    if isinstance(value, list):
        return "".join(map(join_text, value))
    if isinstance(value, dict):
        kind = value.get("t")
        content = value.get("c")
        if kind in {"Str", "Code", "CodeBlock", "Math"}:
            return content if kind == "Str" else content[1]
        if kind in {"Space", "SoftBreak", "LineBreak"}:
            return " "
        if kind in {"Link", "Span", "Header"}:
            return join_text(content[-2] if kind == "Link" else content[-1])
        return join_text(content)
    return ""


def prepare_doc_ast(md_ast):
    doc = deepcopy(md_ast)
    blocks = doc["blocks"]
    meta = dict(doc.get("meta", {}))

    if blocks and blocks[0]["t"] == "Header" and blocks[0]["c"][0] == 1:
        meta["title"] = {"t": "MetaInlines", "c": blocks.pop(0)["c"][2]}
    if (blocks and blocks[0]["t"] == "Para" and len(blocks[0]["c"]) == 1
            and blocks[0]["c"][0]["t"] == "Emph"):
        meta["subtitle"] = {"t": "MetaInlines", "c": blocks.pop(0)["c"][0]["c"]}

    cleaned = []
    for block in blocks:
        if block["t"] == "HorizontalRule":
            continue
        if block["t"] == "Header":
            block["c"][0] = max(1, block["c"][0] - 1)
        cleaned.append(block)
    doc["meta"] = meta
    doc["blocks"] = cleaned
    return doc


def apply_table_widths(block):
    if block.get("t") != "Table":
        return block
    colspecs = block["c"][2]
    n = len(colspecs)
    if n == 2:
        widths = [0.24, 0.72]
    elif n == 3:
        widths = [0.22, 0.36, 0.38]
    else:
        widths = [round(0.96 / n, 3)] * n
    block["c"][2] = [[spec[0], {"t": "ColWidth", "c": w}] for spec, w in zip(colspecs, widths)]
    return block


def prepare_pdf_ast(doc_ast, layout_path, ref_heading):
    pdf = deepcopy(doc_ast)
    layout = layout_path.read_bytes()
    identifier = sha256(ast_bytes(doc_ast) + layout).hexdigest()[:32]
    trailer = r"\AtBeginDocument{\special{pdf:trailerid [<%s><%s>]}}" % (identifier, identifier)
    pdf["meta"]["header-includes"] = {
        "t": "MetaBlocks",
        "c": [{"t": "RawBlock", "c": ["latex", layout.decode("utf-8") + "\n" + trailer]}],
    }
    blocks = []
    references = False
    for block in pdf["blocks"]:
        block = apply_table_widths(block)
        if block["t"] == "Header" and block["c"][0] == 1:
            heading_text = join_text(block).strip()
            if heading_text == ref_heading:
                references = True
                blocks.append({"t": "RawBlock", "c": ["latex", r"\vspace{0.55\baselineskip}\begingroup\small"]})
            else:
                blocks.append({"t": "RawBlock", "c": ["latex", r"\clearpage"]})
        blocks.append(block)
    if references:
        blocks.append({"t": "RawBlock", "c": ["latex", r"\endgroup"]})
    pdf["blocks"] = blocks
    return pdf


def verify_pdf(pdf_path, require_cjk_font):
    page_text = run("pdftotext", "-raw", str(pdf_path), "-").decode("utf-8")
    pages = [page for page in page_text.split("\f") if page.strip()]
    if len(pages) < 4:
        raise ValueError(f"{pdf_path.name}: unexpectedly few PDF pages ({len(pages)})")
    fonts = run("pdffonts", str(pdf_path)).decode("utf-8")
    if require_cjk_font:
        if not any("NotoSansCJKsc" in line and re.search(r"yes\s+yes\s+yes", line) for line in fonts.splitlines()):
            raise ValueError(f"{pdf_path.name}: missing embedded Noto Sans CJK SC font with Unicode mapping.")
    else:
        if not any(re.search(r"yes\s+yes\s+yes", line) for line in fonts.splitlines()):
            raise ValueError(f"{pdf_path.name}: no embedded Unicode-mapped font detected.")
    return len(pages)


def build_one(spec, check_only):
    source_md = ROOT / f"{spec['stem']}.md"
    md_ast = json.loads(run("pandoc", str(source_md), "-f", FORMAT, "-t", "json"))
    doc_ast = prepare_doc_ast(md_ast)
    pdf_ast = prepare_pdf_ast(doc_ast, spec["layout"], spec["ref_heading"])

    with TemporaryDirectory(prefix=f"open-inquiry-guide-{spec['id']}-") as scratch_dir:
        pdf = Path(scratch_dir) / f"{spec['stem']}.pdf"
        run(
            "pandoc", "-f", "json", "--pdf-engine=xelatex", "-o", str(pdf),
            "-V", "colorlinks", "-V", "linkcolor=teal", "-V", "urlcolor=teal",
            *spec["pandoc_args"],
            data=ast_bytes(pdf_ast),
        )
        pages = verify_pdf(pdf, spec["require_cjk_font"])
        packaged = ROOT / pdf.name
        if check_only:
            if not packaged.is_file():
                raise ValueError(f"Missing packaged output: {packaged.name}")
            if pdf.read_bytes() != packaged.read_bytes():
                raise ValueError(f"Packaged {packaged.name} differs from deterministic rebuild.")
        else:
            packaged.write_bytes(pdf.read_bytes())
        return packaged.name, pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify packaged PDFs match deterministic rebuild.")
    args = parser.parse_args()

    results = [build_one(spec, args.check) for spec in GUIDES]
    mode = "Verified" if args.check else "Built"
    summary = ", ".join(f"{name} ({pages} pages)" for name, pages in results)
    print(f"{mode}: {summary} — fonts and content verified.")


if __name__ == "__main__":
    main()
