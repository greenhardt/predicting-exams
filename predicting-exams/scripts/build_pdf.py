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
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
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

MAX_W = 6.5 * inch  # printable width on letter paper with 1-inch margins
MATH_DPI = 200

# Layout for a choice letter beside its math or image (see labeled()).
CHOICE_ROW = TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (0, 0), 18),
    ("TOPPADDING", (0, 0), (-1, -1), 1),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
])

# Answer-key lines shown under each question, in order: (JSON field, label, style).
# "solution_math" is drawn as an image right after "solution".
KEY_FIELDS = [
    ("solution", "Solution", BODY),
    ("mark_scheme", "Points", SMALL),
    ("source", "Source", SMALL),
    ("twist", "Twist", SMALL),
]


def esc(text):
    """Escape text for a reportlab Paragraph and keep line breaks."""
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>")


def is_math(value):
    """True for a string wrapped in $...$."""
    s = str(value).strip()
    return len(s) > 1 and s.startswith("$") and s.endswith("$")


def fit(img, width, height, max_h=None):
    """Scale an image to fit MAX_W and max_h, left-aligned.

    With max_h the image is scaled to fill the box; without it, it only shrinks.
    """
    r = min(MAX_W / width, max_h / height) if max_h else min(MAX_W / width, 1)
    img.drawWidth, img.drawHeight = width * r, height * r
    img.hAlign = "LEFT"
    return img


def math_image(expr, fontsize=13):
    """Render a mathtext expression to an inline PNG image."""
    expr = expr.strip()
    if not (expr.startswith("$") and expr.endswith("$")):
        expr = f"${expr}$"
    fig = plt.figure(figsize=(0.01, 0.01))
    fig.text(0, 0, expr, fontsize=fontsize)
    buf = io.BytesIO()
    fig.savefig(buf, dpi=MATH_DPI, format="png", bbox_inches="tight", pad_inches=0.04, transparent=True)
    plt.close(fig)
    buf.seek(0)
    img = Image(buf)
    scale = 72 / MATH_DPI  # pixels to points
    return fit(img, img.imageWidth * scale, img.imageHeight * scale)


def file_image(path, max_h=3.2 * inch):
    """Load a graph or picture, scaled to fit the page width and max_h."""
    img = Image(path)
    return fit(img, img.imageWidth, img.imageHeight, max_h)


def labeled(letter_, flowable):
    """Put a choice letter and its math or image side by side."""
    t = Table([[Paragraph(f"({letter_})", BODY), flowable]], colWidths=[0.8 * inch, None], hAlign="LEFT")
    t.setStyle(CHOICE_ROW)
    return t


def choice_block(letter_, choice, base):
    """One answer choice: math, an image, or plain text."""
    if is_math(choice):
        return labeled(letter_, math_image(choice, 15))
    if isinstance(choice, dict) and choice.get("image"):
        return labeled(letter_, file_image(os.path.join(base, choice["image"]), max_h=1.8 * inch))
    return Paragraph(f"({letter_}) {esc(choice)}", CHOICE)


def key_lines(q):
    """The answer, solution, mark scheme, source and twist for the key."""
    parts = [Spacer(1, 4), Paragraph(f"<b>Answer:</b> {esc(q.get('answer', ''))}", BODY)]
    for field, label, style in KEY_FIELDS:
        if q.get(field):
            parts.append(Paragraph(f"<b>{label}:</b> {esc(q[field])}", style))
        if field == "solution" and q.get("solution_math"):
            parts.append(math_image(q["solution_math"], 14))
    return parts


def question_block(q, base, with_key):
    """One question, kept on a single page: header, text, math, image, choices, then key or blank space."""
    pts = q.get("points")
    head = f"{q.get('number', '')}."
    if pts is not None:
        head += f"  ({pts} point{'s' if pts != 1 else ''})"
    parts = [Paragraph(head, QHEAD)]
    if q.get("text"):
        parts.append(Paragraph(esc(q["text"]), BODY))
    if q.get("math"):
        parts += [Spacer(1, 4), math_image(q["math"], 17), Spacer(1, 4)]
    if q.get("image"):
        parts += [Spacer(1, 4), file_image(os.path.join(base, q["image"]))]
    parts += [choice_block(chr(ord("A") + i), c, base) for i, c in enumerate(q.get("choices", []))]
    if with_key:
        parts += key_lines(q)
    else:
        parts += [Spacer(1, 16) for _ in range(int(q.get("space_lines", 0)))]
    parts.append(Spacer(1, 14))
    return KeepTogether(parts)


def build(data, base, out_path, with_key):
    """Write one PDF: the exam (with_key=False) or the answer key (with_key=True)."""
    questions = data["questions"]
    title = data.get("title", "Practice exam")
    doc = SimpleDocTemplate(out_path, pagesize=letter, leftMargin=inch, rightMargin=inch,
                            topMargin=0.8 * inch, bottomMargin=0.8 * inch,
                            title=title + (" - answer key" if with_key else ""))
    story = [Paragraph(esc(title) + (" - Answer key" if with_key else ""), TITLE)]
    if data.get("course"):
        story.append(Paragraph(esc(data["course"]), SUB))
    total = sum(q.get("points") or 0 for q in questions)
    meta = f"{len(questions)} questions, {total} points"
    if data.get("time_minutes"):
        meta += f", {data['time_minutes']} minutes"
    story += [Paragraph(meta, SUB), Spacer(1, 12)]
    if not with_key:
        story += [Paragraph("• " + esc(line), BODY) for line in data.get("instructions", [])]
        story.append(Spacer(1, 6))
        if data.get("name_line", True):
            story.append(Paragraph("Name: ______________________________", BODY))
        story.append(Spacer(1, 14))
    for q in questions:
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
    exam_pdf, key_pdf = os.path.join(out, "exam.pdf"), os.path.join(out, "key.pdf")
    build(data, base, exam_pdf, with_key=False)
    build(data, base, key_pdf, with_key=True)
    print(f"Wrote {exam_pdf} and {key_pdf}")


if __name__ == "__main__":
    main()
