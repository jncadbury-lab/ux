"""Generate PDF from the Kind Bag SEO strategy using reportlab."""
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT

WIDTH, HEIGHT = A4

def build_styles():
    ss = getSampleStyleSheet()
    styles = {}
    styles["title"] = ParagraphStyle("Title", parent=ss["Title"], fontSize=26, spaceAfter=6, textColor=HexColor("#1e1e1e"), alignment=TA_CENTER)
    styles["subtitle"] = ParagraphStyle("Subtitle", parent=ss["Normal"], fontSize=12, textColor=HexColor("#666666"), alignment=TA_CENTER, spaceAfter=4)
    styles["h2"] = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=16, spaceBefore=18, spaceAfter=6, textColor=HexColor("#1e1e1e"), borderWidth=0)
    styles["h3"] = ParagraphStyle("H3", parent=ss["Heading3"], fontSize=13, spaceBefore=12, spaceAfter=4, textColor=HexColor("#2d3748"))
    styles["h4"] = ParagraphStyle("H4", parent=ss["Heading4"], fontSize=11, spaceBefore=8, spaceAfter=3, textColor=HexColor("#4a5568"))
    styles["body"] = ParagraphStyle("Body", parent=ss["Normal"], fontSize=9.5, leading=13, spaceAfter=4, textColor=HexColor("#333333"))
    styles["bullet"] = ParagraphStyle("Bullet", parent=ss["Normal"], fontSize=9.5, leading=13, leftIndent=20, bulletIndent=10, spaceAfter=2, textColor=HexColor("#333333"))
    styles["checkbox"] = ParagraphStyle("Checkbox", parent=ss["Normal"], fontSize=9.5, leading=13, leftIndent=20, bulletIndent=10, spaceAfter=2, textColor=HexColor("#333333"))
    styles["numbered"] = ParagraphStyle("Numbered", parent=ss["Normal"], fontSize=9.5, leading=13, leftIndent=20, bulletIndent=10, spaceAfter=2, textColor=HexColor("#333333"))
    styles["code"] = ParagraphStyle("Code", parent=ss["Code"], fontSize=7.5, leading=9.5, backColor=HexColor("#f5f5f5"), leftIndent=10, rightIndent=10, spaceBefore=4, spaceAfter=4, textColor=HexColor("#333333"))
    styles["quote"] = ParagraphStyle("Quote", parent=ss["Normal"], fontSize=9, leading=12, leftIndent=15, textColor=HexColor("#555555"), fontName="Helvetica-Oblique", spaceAfter=4)
    return styles

def clean_md(text):
    """Convert markdown bold/italic to reportlab XML."""
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
    text = re.sub(r'`(.+?)`', r'<font face="Courier" size="8">\1</font>', text)
    return text

def parse_table(lines):
    """Parse markdown table lines into headers and rows."""
    headers = [c.strip() for c in lines[0].split("|")[1:-1]]
    rows = []
    for line in lines[2:]:  # skip separator
        cells = [c.strip() for c in line.split("|")[1:-1]]
        rows.append(cells)
    return headers, rows

def make_table(headers, rows, styles):
    """Create a reportlab Table from headers and rows."""
    data = [[Paragraph(f"<b>{clean_md(h)}</b>", styles["body"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(clean_md(c), styles["body"]) for c in row])

    col_count = len(headers)
    avail = WIDTH - 30 * mm
    col_w = avail / col_count

    t = Table(data, colWidths=[col_w] * col_count, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#2d3748")),
        ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#ffffff")),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#ffffff"), HexColor("#f7fafc")]),
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#cccccc")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t

def generate_pdf(md_path, out_path):
    styles = build_styles()

    with open(md_path, "r") as f:
        lines = f.readlines()

    story = []

    # Title page
    story.append(Spacer(1, 80))
    story.append(Paragraph("Kind Bag SEO Strategy", styles["title"]))
    story.append(Spacer(1, 8))
    story.append(Paragraph("kindbag.co", styles["subtitle"]))
    story.append(Spacer(1, 20))
    story.append(Paragraph("Full 12-Month SEO Strategy &amp; Implementation Plan", styles["subtitle"]))
    story.append(Paragraph("Date: 2026-03-13", styles["subtitle"]))
    story.append(Paragraph("Industry: E-commerce (Sustainable Fashion &amp; Accessories)", styles["subtitle"]))
    story.append(Paragraph("Platform: Shopify (UK &amp; US storefronts)", styles["subtitle"]))
    story.append(Spacer(1, 40))
    story.append(HRFlowable(width="60%", color=HexColor("#cccccc")))
    story.append(Spacer(1, 15))
    story.append(Paragraph("Prepared using Claude SEO Analysis Skill", ParagraphStyle("footer", parent=styles["subtitle"], fontSize=10, textColor=HexColor("#999999"))))
    story.append(PageBreak())

    i = 0
    in_code = False
    code_buf = []
    table_buf = []

    while i < len(lines):
        line = lines[i].rstrip("\n")
        i += 1

        # Skip front matter
        if line.startswith("# Kind Bag") or line.startswith("**Date:") or line.startswith("**Industry:") or line.startswith("**Platform:") or line.startswith("**Status:"):
            continue

        # Code blocks
        if line.startswith("```"):
            if in_code:
                code_text = "\n".join(code_buf).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace(" ", "&nbsp;")
                code_html = "<br/>".join(code_text.split("\n"))
                story.append(Paragraph(code_html, styles["code"]))
                code_buf = []
                in_code = False
            else:
                # Flush table
                if table_buf:
                    headers, rows = parse_table(table_buf)
                    story.append(make_table(headers, rows, styles))
                    table_buf = []
                in_code = True
            continue
        if in_code:
            code_buf.append(line)
            continue

        # Tables
        if "|" in line and line.strip().startswith("|"):
            table_buf.append(line)
            continue
        elif table_buf:
            headers, rows = parse_table(table_buf)
            story.append(make_table(headers, rows, styles))
            table_buf = []

        # Headings
        if line.startswith("#### "):
            story.append(Paragraph(clean_md(line[5:]), styles["h4"]))
        elif line.startswith("### "):
            story.append(Paragraph(clean_md(line[4:]), styles["h3"]))
        elif line.startswith("## "):
            story.append(Paragraph(clean_md(line[3:]), styles["h2"]))
            story.append(HRFlowable(width="100%", color=HexColor("#e2e2e2"), thickness=0.5))
        elif line.startswith("# "):
            story.append(Paragraph(clean_md(line[2:]), styles["title"]))

        # HR
        elif line.strip() == "---":
            story.append(Spacer(1, 6))

        # Checkboxes
        elif re.match(r'^- \[[ x]\]', line.strip()):
            text = re.sub(r'^- \[[ x]\]\s*', '', line.strip())
            box = "\u2610 " # empty checkbox
            story.append(Paragraph(f"{box}{clean_md(text)}", styles["checkbox"]))

        # Bullets
        elif line.strip().startswith("- "):
            text = line.strip()[2:]
            story.append(Paragraph(f"\u2022 {clean_md(text)}", styles["bullet"]))

        # Numbered list
        elif re.match(r'^\d+\.', line.strip()):
            m = re.match(r'^(\d+\.)\s*(.*)', line.strip())
            if m:
                story.append(Paragraph(f"{m.group(1)} {clean_md(m.group(2))}", styles["numbered"]))

        # Blockquote
        elif line.strip().startswith("> "):
            text = line.strip()[2:]
            story.append(Paragraph(clean_md(text), styles["quote"]))

        # Regular text
        elif line.strip():
            story.append(Paragraph(clean_md(line.strip()), styles["body"]))

    # Flush remaining table
    if table_buf:
        headers, rows = parse_table(table_buf)
        story.append(make_table(headers, rows, styles))

    # Build PDF
    doc = SimpleDocTemplate(
        out_path,
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm,
    )
    doc.build(story)
    print(f"PDF saved to: {out_path}")

if __name__ == "__main__":
    generate_pdf(
        "/home/user/ux/docs/superpowers/plans/2026-03-13-kindbag-seo-strategy.md",
        "/home/user/ux/docs/superpowers/plans/2026-03-13-kindbag-seo-strategy.pdf"
    )
