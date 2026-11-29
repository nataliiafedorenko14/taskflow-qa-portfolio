"""Overlay a compact 'Проекты' block (GitHub portfolio) onto the CV PDF,
matching its fonts/colors, and add a clickable link annotation."""
import io

import pikepdf
from reportlab.lib.colors import Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

SRC = "CV_Fedorenko_Natalia_QA.pdf"
DST = "CV_Fedorenko_Natalia_QA_github.pdf"
FONTS = "/Users/natasha/Library/Application Support/kimi-desktop/daimon-share/daimon/runtime/python/fonts"

PAGE_W, PAGE_H = 595.2756, 841.8898
LEFT = 48.52
INDENT = 10.0

BLUE = Color(0.058824, 0.298039, 0.505882)
DARK = Color(0.101961, 0.101961, 0.101961)
GRAY_LINE = Color(0.85, 0.85, 0.85)

pdfmetrics.registerFont(TTFont("NSC", f"{FONTS}/NotoSansSC-Regular.ttf"))
pdfmetrics.registerFont(TTFont("NSC-Bold", f"{FONTS}/NotoSansSC-Bold.ttf"))

URL = "https://github.com/nataliiafedorenko14/taskflow-qa-portfolio"
URL_TEXT = "github.com/nataliiafedorenko14/taskflow-qa-portfolio"

HEADING = "Проекты"
L1_PRE = "GitHub-портфолио: "
L2 = "Учебный проект по автоматизации тестирования: 28 API-тестов на pytest,"
L3 = "UI-тесты на XCUITest, CI на GitHub Actions с автозапуском на каждый пуш."

# top-based layout (points from page top), matching the CV metrics
H_TOP, BODY_SIZE = 792.0, 9.1
L1_TOP, L2_TOP, L3_TOP = 805.0, 816.0, 827.0

buf = io.BytesIO()
c = canvas.Canvas(buf, pagesize=(PAGE_W, PAGE_H))

# heading
c.setFont("NSC-Bold", 10.5)
c.setFillColor(BLUE)
y_h = PAGE_H - H_TOP - 10.5
c.drawString(LEFT, y_h, HEADING)
# thin underline like other section headings
c.setStrokeColor(GRAY_LINE)
c.setLineWidth(0.6)
c.line(LEFT, y_h - 3.5, PAGE_W - LEFT, y_h - 3.5)

# bullet + first line (prefix + URL)
c.setFillColor(DARK)
c.setFont("NSC", BODY_SIZE)
y1 = PAGE_H - L1_TOP - BODY_SIZE
c.drawString(LEFT, y1, "•")
x_text = LEFT + INDENT
c.drawString(x_text, y1, L1_PRE)
url_x = x_text + pdfmetrics.stringWidth(L1_PRE, "NSC", BODY_SIZE)
c.setFillColor(BLUE)
c.drawString(url_x, y1, URL_TEXT)
url_w = pdfmetrics.stringWidth(URL_TEXT, "NSC", BODY_SIZE)

# continuation lines
c.setFillColor(DARK)
y2 = PAGE_H - L2_TOP - BODY_SIZE
c.drawString(x_text, y2, L2)
y3 = PAGE_H - L3_TOP - BODY_SIZE
c.drawString(x_text, y3, L3)

c.showPage()
c.save()
buf.seek(0)

# merge overlay onto the original page
src = pikepdf.Pdf.open(SRC)
ovl = pikepdf.Pdf.open(buf)
src.pages[0].add_overlay(ovl.pages[0])

# clickable link annotation over the URL
rect = pikepdf.Array([url_x, y1 - 2, url_x + url_w, y1 + BODY_SIZE])
ann = pikepdf.Dictionary(
    Type=pikepdf.Name.Annot,
    Subtype=pikepdf.Name.Link,
    Rect=rect,
    Border=pikepdf.Array([0, 0, 0]),
    A=pikepdf.Dictionary(S=pikepdf.Name.URI, URI=URL),
)
ann_obj = src.make_indirect(ann)
page = src.pages[0]
if pikepdf.Name.Annots in page:
    page.Annots.append(ann_obj)
else:
    page.Annots = pikepdf.Array([ann_obj])

src.save(DST)
print("saved", DST)
