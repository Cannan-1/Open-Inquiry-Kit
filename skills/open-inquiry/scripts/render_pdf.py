#!/usr/bin/env python3
"""Render a local, explicitly paged manuscript using the discussion layout."""
import argparse
import base64
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import sys
import unicodedata
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject

HERE = Path(__file__).resolve().parent


def parse(source, lang):
    text = source.read_text(encoding="utf-8-sig").strip()
    if not text.startswith("# "):
        raise ValueError("The first line must be a manuscript title")
    data = {"title": text.splitlines()[0][2:], "lang": lang, "pages": [], "images": {}}
    pieces = re.split(r"(?m)^<!-- page( tight)? -->\s*$", text)
    for i in range(0, len(pieces), 2):
        page = pieces[i].strip()
        blocks = [b.strip() for b in re.split(r"\n[ \t]*\n", page) if b.strip()]
        if not blocks:
            raise ValueError("Empty manuscript page")
        first = next((b for b in blocks if b.startswith("#")), "Page " + str(i//2+1))
        data["pages"].append({"blocks": blocks, "heading": first.lstrip("# "), "tight": bool(i and pieces[i-1])})
        for ref in re.findall(r"(?m)^!\[.*\]\(([^)]+)\)$", page):
            image = (source.parent / ref).resolve(strict=True)
            image.relative_to(source.parent.resolve())
            mime = {".svg": "svg+xml", ".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg"}[image.suffix.lower()]
            data["images"][ref] = "data:image/" + mime + ";base64," + base64.b64encode(image.read_bytes()).decode("ascii")
    return data


def normalize_glyphs(reader):
    def mapped(m):
        char = chr(int(m.group(2), 16))
        value = {"⻓": "长", "⻆": "角", "⻄": "西"}.get(char, unicodedata.normalize("NFKC", char))
        return m.group(1) + "<%04X>" % ord(value)
    seen = set()
    for page in reader.pages:
        for obj in page["/Resources"]["/Font"].get_object().values():
            font = obj.get_object()
            if "DengXian" not in font["/BaseFont"] or id(font) in seen or "/ToUnicode" not in font:
                continue
            seen.add(id(font))
            table = font["/ToUnicode"].get_data().decode("ascii")
            table = re.sub(r"(?m)^(<[0-9A-F]{4}>\s+)<(2(?:F[0-9A-F]{2}|E[89A-F][0-9A-F]))>$", mapped, table)
            stream = DecodedStreamObject()
            stream.set_data(table.encode("ascii"))
            font[NameObject("/ToUnicode")] = stream.flate_encode()


def footers(n, short, lang):
    fonts = Path(os.environ.get("OIK_FONT_DIR", "C:/Windows/Fonts"))
    for key, name in (("Cal", "calibri.ttf"), ("Deng", "Deng.ttf")):
        pdfmetrics.registerFont(TTFont(key, str(fonts / name)))
    face = "Deng" if lang.startswith("zh") else "Cal"
    stream = io.BytesIO()
    c = canvas.Canvas(stream, pagesize=(612, 792), invariant=1, pageCompression=1)
    for no in range(1, n+1):
        c.setFillColorRGB(.06, .06, .06)
        shift = max(0, pdfmetrics.stringWidth(str(no), "Cal", 11) - 5.6)
        c.setFont(face, 8.8 if face == "Deng" else 9.8)
        c.drawRightString(532.55-shift, 38.4, short)
        c.setFont("Cal", 9.15)
        c.drawString(539.15-shift, 38.42, "|")
        c.setFont("Cal", 11)
        c.drawRightString(554.4, 38.25, str(no))
        c.showPage()
    c.save()
    stream.seek(0)
    return PdfReader(stream)


def render(source, dest, short, lang="zh-CN"):
    source, dest = Path(source).resolve(), Path(dest).resolve()
    if source == dest or dest.suffix.lower() != ".pdf":
        raise ValueError("Choose a distinct PDF output")
    spec = parse(source, lang)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as folder:
        tmp = Path(folder)
        job, body = tmp / "job.json", tmp / "body.pdf"
        job.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
        env = dict(os.environ, TMP=str(tmp), TEMP=str(tmp))
        bundled = Path(sys.executable).resolve().parent.parent / "node/node_modules"
        if bundled.is_dir() and not env.get("NODE_PATH"):
            env["NODE_PATH"] = str(bundled)
        node = shutil.which("node")
        if not node:
            raise RuntimeError("Install Node with Playwright and KaTeX for PDF publishing")
        subprocess.run([node, str(HERE / "discussion.cjs"), str(job), str(body)],
                       check=True, timeout=100, env=env)
        pdf = PdfReader(io.BytesIO(body.read_bytes()))
        n = len(spec["pages"])
        if len(pdf.pages) != n:
            raise ValueError(f"Expected {n} pages, got {len(pdf.pages)}")
        normalize_glyphs(pdf)
        footer = footers(n, short, lang)
        writer = PdfWriter()
        for i, page in enumerate(pdf.pages):
            if (round(page.mediabox.width), round(page.mediabox.height)) != (612, 792):
                raise ValueError("Unexpected sheet dimensions")
            page.merge_page(footer.pages[i])
            writer.add_page(page).compress_content_streams()
            writer.add_outline_item(spec["pages"][i]["heading"], i)
        writer.add_metadata({"/Title": spec["title"], "/Subject": short, "/Creator": "Open Inquiry Kit",
                             "/Producer": "Chromium, ReportLab and pypdf"})
        result = tmp / "result.pdf"
        with result.open("wb") as f:
            writer.write(f)
        with result.open("rb") as f:
            check = PdfReader(f)
            if len(check.pages) != n or any(len(p.extract_text().strip()) < 10 for p in check.pages):
                raise ValueError("Inspect text extraction")
        os.replace(result, dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--short", required=True)
    parser.add_argument("--lang", default="zh-CN")
    args = parser.parse_args()
    render(args.source, args.dest, args.short, args.lang)
