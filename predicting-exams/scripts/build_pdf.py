#!/usr/bin/env python3
"""Build a practice exam PDF and a separate answer-key PDF from one JSON file.

Usage:
    python build_pdf.py exam.json [output_folder]

Writes <output_folder>/exam.pdf (questions only) and <output_folder>/key.pdf
(answers, worked solutions and sources). The output folder defaults to the
JSON file's folder.

This script works offline. It reads only the JSON file and the images it
names, and writes only the two PDFs. It makes no network calls.
Needs: reportlab and matplotlib (pip install reportlab matplotlib).

See ../assets/exam-template.json for the input format. Math goes in
"math", "solution_math" or a choice wrapped in $...$, written in LaTeX-style
mathtext (for example "\\sum_{n=1}^{\\infty} \\frac{1}{n^2}").
"""

import io
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from reportlab.lib.enums import TA_CENTER  # noqa: E402
from reportlab.lib.pagesizes import letter  # noqa: E402
from reportlab.lib.styles import ParagraphStyle  # noqa: E402
from reportlab.lib.units import inch  # noqa: E402
from reportlab.pdfbase import pdfmetrics  # noqa: E402
from reportlab.pdfbase.ttfonts import TTFont  # noqa: E402
from reportlab.platypus import (  # noqa: E402
    Image,
    KeepTogether,
    PageBreak,
    Table,
    TableStyle,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

# DejaVu ships with matplotlib and covers math symbols such as ∑ √ ∞ ∫ ≤.
_FONT_DIR = os.path.join(matplotlib.get_data_path(), "fonts", "ttf")
pdfmetrics.registerFont(TTFont("DejaVu", os.path.join(_FONT_DIR, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", os.path.join(_FONT_DIR, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFontFamily("DejaVu", normal="DejaVu", bold="DejaVu-Bold")

BODY = ParagraphStyle("body", fontName="DejaVu", fontSize=11, leading=15)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=9.5, leading=13)
TITLE = ParagraphStyle("title", parent=BODY, fontName="DejaVu-Bold", fontSize=16, leading=20, alignment=TA_CENTER)
SUB = ParagraphStyle("sub", parent=BODY, alignment=TA_CENTER)
QHEAD = ParagraphStyle("qhead", parent=BODY, fontName="DejaVu-Bold")
CHOICE = ParagraphStyle("choice", parent=BODY, leftIndent=18)

MAX_W = 6.5 * inch


def esc(text):
    return (str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")).replace("\n", "<br/>")


def math_image(expr, fontsize=13):
    """Render a mathtext expression to an inline PNG image."""
    expr = expr.strip()
    if not (expr.startswith("$") and expr.endswith("$")):
        expr = f"${expr}$"
    fig = plt.figure(figsize=(0.01, 0.01))
    fig.text(0, 0, expr, fontsize=fontsize)
    buf = io.BytesIO()
    fig.savefig(buf, dpi=200, format="png", bbox_inches="tight", pad_inches=0.04, transparent=True)
    plt.close(fig)
    buf.seek(0)
    img = Image(buf)
    scale = 72 / 200
    img.drawWidth, img.drawHeight = img.imageWidth * scale, img.imageHeight * scale
    if img.drawWidth > MAX_W:
        r = MAX_W / img.drawWidth
        img.drawWidth, img.drawHeight = MAX_W, img.drawHeight * r
    img.hAlign = "LEFT"
    return img


def file_image(path, max_h=3.2 * inch):
    img = Image(path)
    w, h = img.imageWidth, img.imageHeight
    r = min(MAX_W / w, max_h / h)
    img.drawWidth, img.drawHeight = w * r, h * r
    img.hAlign = "LEFT"
    return img


def is_math(s):
    s = str(s).strip()
    return len(s) > 1 and s.startswith("$") and s.endswith("$")


def labeled(letter_, flowable):
    """Put a choice letter and its math or image side by side."""
    t = Table([[Paragraph(f"({letter_})", BODY), flowable]], colWidths=[0.8 * inch, None], hAlign="LEFT")
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("LEFTPADDING", (0, 0), (0, 0), 18),
                           ("TOPPADDING", (0, 0), (-1, -1), 1),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    return t


def question_block(q, base, with_key):
    parts = []
    pts = q.get("points")
    head = f"{q.get('number', '')}."
    if pts is not None:
        head += f"  ({pts} point{'s' if pts != 1 else ''})"
    parts.append(Paragraph(head, QHEAD))
    if q.get("text"):
        parts.append(Paragraph(esc(q["text"]), BODY))
    if q.get("math"):
        parts += [Spacer(1, 4), math_image(q["math"], 17), Spacer(1, 4)]
    if q.get("image"):
        parts += [Spacer(1, 4), file_image(os.path.join(base, q["image"]))]
    for i, c in enumerate(q.get("choices", [])):
        letter_ = chr(ord("A") + i)
        if is_math(c):
            parts.append(labeled(letter_, math_image(c, 15)))
        elif isinstance(c, dict) and c.get("image"):
            parts.append(labeled(letter_, file_image(os.path.join(base, c["image"]), max_h=1.8 * inch)))
        else:
            parts.append(Paragraph(f"({letter_}) {esc(c)}", CHOICE))
    if with_key:
        parts.append(Spacer(1, 4))
        parts.append(Paragraph(f"<b>Answer:</b> {esc(q.get('answer', ''))}", BODY))
        if q.get("solution"):
            parts.append(Paragraph(f"<b>Solution:</b> {esc(q['solution'])}", BODY))
        if q.get("solution_math"):
            parts.append(math_image(q["solution_math"], 14))
        if q.get("mark_scheme"):
            parts.append(Paragraph(f"<b>Points:</b> {esc(q['mark_scheme'])}", SMALL))
        if q.get("source"):
            parts.append(Paragraph(f"<b>Source:</b> {esc(q['source'])}", SMALL))
        if q.get("twist"):
            parts.append(Paragraph(f"<b>Twist:</b> {esc(q['twist'])}", SMALL))
    else:
        for _ in range(int(q.get("space_lines", 0))):
            parts.append(Spacer(1, 16))
    parts.append(Spacer(1, 14))
    return KeepTogether(parts)


def build(data, base, out_path, with_key):
    doc = SimpleDocTemplate(out_path, pagesize=letter, leftMargin=inch, rightMargin=inch,
                            topMargin=0.8 * inch, bottomMargin=0.8 * inch,
                            title=data.get("title", "Practice exam") + (" - answer key" if with_key else ""))
    story = [Paragraph(esc(data.get("title", "Practice exam")) + (" - Answer key" if with_key else ""), TITLE)]
    if data.get("course"):
        story.append(Paragraph(esc(data["course"]), SUB))
    total = sum(q.get("points", 0) or 0 for q in data["questions"])
    meta = f"{len(data['questions'])} questions, {total} points"
    if data.get("time_minutes"):
        meta += f", {data['time_minutes']} minutes"
    story += [Paragraph(meta, SUB), Spacer(1, 12)]
    if not with_key:
        for line in data.get("instructions", []):
            story.append(Paragraph("• " + esc(line), BODY))
        story.append(Spacer(1, 6))
        if data.get("name_line", True):
            story.append(Paragraph("Name: ______________________________", BODY))
        story.append(Spacer(1, 14))
    for q in data["questions"]:
        story.append(question_block(q, base, with_key))
        if q.get("page_break_after"):
            story.append(PageBreak())
    doc.build(story)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    base = os.path.dirname(os.path.abspath(src))
    out = sys.argv[2] if len(sys.argv) > 2 else base
    os.makedirs(out, exist_ok=True)
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    build(data, base, os.path.join(out, "exam.pdf"), with_key=False)
    build(data, base, os.path.join(out, "key.pdf"), with_key=True)
    print(f"Wrote {os.path.join(out, 'exam.pdf')} and {os.path.join(out, 'key.pdf')}")


if __name__ == "__main__":
    main()
