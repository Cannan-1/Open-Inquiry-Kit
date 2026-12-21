#!/usr/bin/env python3
"""Typeset the field guides and the research example with the installed layout."""
import argparse
import hashlib
from pathlib import Path
import shutil
import sys
import tempfile
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "skills/open-inquiry/scripts"))
from render_pdf import render
from figure import plot

DOCS = (
    ("开放问题研究使用指南", "开放问题研究", "zh-CN"),
    ("USER_GUIDE", "Open Inquiry", "en"),
    ("写作示例", "环上弛豫", "zh-CN"),
)


def inspect_pdf(path, short, lang):
    pdf = PdfReader(path)
    if len(pdf.pages) != 4 or len(pdf.outline) != 4:
        raise ValueError(f"Check pagination or bookmarks in {path}")
    used = set()
    for no, page in enumerate(pdf.pages, 1):
        if (round(page.mediabox.width), round(page.mediabox.height)) != (612, 792):
            raise ValueError(f"Page size in {path.name} p.{no}")
        text = page.extract_text()
        if len(text.strip()) < 200 or short not in text or not text.rstrip().endswith(str(no)):
            raise ValueError(f"Check extracted text in {path.name} p.{no}")
        for ref in page["/Resources"]["/Font"].get_object().values():
            font = ref.get_object()
            name = str(font["/BaseFont"]).split("+")[-1]
            if name == "/Helvetica":  # Empty ReportLab canvas preamble.
                continue
            used.add(name)
            if "/DescendantFonts" in font:
                font = font["/DescendantFonts"][0].get_object()
            descriptor = font["/FontDescriptor"]
            if not any(k in descriptor for k in ("/FontFile", "/FontFile2", "/FontFile3")):
                raise ValueError(f"Missing font program for {name}")
    required = {"Calibri", "KaTeX_Main-Regular"}
    if lang.startswith("zh"):
        required.add("DengXian")
    if required - used:
        raise ValueError(f"Missing fonts in {path.name} {sorted(required-used)}")


def fingerprint(path):
    import pypdfium2 as pdfium
    with pdfium.PdfDocument(path) as document:
        pages = []
        for page in document:
            image = page.render(scale=1.5)
            pages.append(hashlib.sha256(bytes(image.buffer)).digest())
            image.close()
            page.close()
        return pages


def main(only_writing=False):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Rebuild privately and compare each rendered page")
    args = parser.parse_args()
    entries = DOCS[-1:] if only_writing else DOCS
    with tempfile.TemporaryDirectory(dir=HERE) as folder:
        tmp = Path(folder)
        svg = tmp / "correlation.svg"
        svg.write_text(plot(), encoding="utf-8", newline="\n")
        if args.check and svg.read_bytes() != (HERE / svg.name).read_bytes():
            raise ValueError("Figure source differs from the recomputed plot")
        for name, short, lang in entries:
            source, pdf = tmp / (name + ".md"), tmp / (name + ".pdf")
            shutil.copyfile(HERE / source.name, source)
            render(source, pdf, short, lang)
            inspect_pdf(pdf, short, lang)
            if args.check:
                ref = HERE / pdf.name
                inspect_pdf(ref, short, lang)
                diffs = [i for i, (a, b) in enumerate(zip(fingerprint(pdf), fingerprint(ref)), 1) if a != b]
                if diffs:
                    raise ValueError(f"{pdf.name} differs from the supplied rendering on pages {diffs}")
            print(pdf.name, "OK", flush=True)
        if not args.check:
            for path in [svg] + [tmp / (name + ".pdf") for name, _, _ in entries]:
                path.replace(HERE / path.name)


if __name__ == "__main__":
    main()
