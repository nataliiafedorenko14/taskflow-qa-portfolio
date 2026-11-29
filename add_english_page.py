"""Append an English version of the CV as page 2, replicating the original
layout (NotoSansSC, blue headings, same structure), incl. the GitHub block."""
import io

import pikepdf
from reportlab.lib.colors import Color
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (HRFlowable, Paragraph, SimpleDocTemplate,
                                Spacer)

SRC = "CV_Fedorenko_Natalia_QA_github.pdf"
DST = "CV_Fedorenko_Natalia_QA_github.pdf"
FONTS = "/Users/natasha/Library/Application Support/kimi-desktop/daimon-share/daimon/runtime/python/fonts"

BLUE = Color(0.058824, 0.298039, 0.505882)
DARK = Color(0.101961, 0.101961, 0.101961)
GRAY = Color(0.333333, 0.333333, 0.333333)

pdfmetrics.registerFont(TTFont("NSC", f"{FONTS}/NotoSansSC-Regular.ttf"))
pdfmetrics.registerFont(TTFont("NSC-Bold", f"{FONTS}/NotoSansSC-Bold.ttf"))
pdfmetrics.registerFontFamily("NSC", normal="NSC", bold="NSC-Bold",
                              italic="NSC", boldItalic="NSC-Bold")

URL = "https://github.com/nataliiafedorenko14/taskflow-qa-portfolio"
URL_TEXT = "github.com/nataliiafedorenko14/taskflow-qa-portfolio"

name = ParagraphStyle("name", fontName="NSC-Bold", fontSize=17, leading=20,
                      textColor=DARK, spaceAfter=2)
subtitle = ParagraphStyle("subtitle", fontName="NSC-Bold", fontSize=11.5,
                          leading=14, textColor=BLUE, spaceAfter=3)
contacts = ParagraphStyle("contacts", fontName="NSC", fontSize=9.1,
                          leading=11, textColor=GRAY, spaceAfter=6)
heading = ParagraphStyle("heading", fontName="NSC-Bold", fontSize=10.5,
                         leading=13, textColor=BLUE, spaceBefore=7,
                         spaceAfter=2)
body = ParagraphStyle("body", fontName="NSC", fontSize=9.1, leading=11.6,
                      textColor=DARK)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=10,
                        bulletIndent=0, spaceAfter=1)
gray_small = ParagraphStyle("gray_small", fontName="NSC", fontSize=8.7,
                            leading=10.5, textColor=GRAY, spaceAfter=1)
job = ParagraphStyle("job", fontName="NSC-Bold", fontSize=9.8, leading=12,
                     textColor=DARK, spaceBefore=4)


def H(text):
    return [Paragraph(text, heading),
            HRFlowable(width="100%", thickness=0.6, color=Color(0.85, 0.85, 0.85),
                       spaceBefore=0, spaceAfter=3)]


story = [
    Paragraph("Natalia Fedorenko", name),
    Paragraph("QA Engineer (Middle)", subtitle),
    Paragraph("Saint Petersburg, Russia | +7 (963) 321-12-11 | "
              "nataliiafedorenko14@gmail.com | Telegram: @natashafedor", contacts),
]
story += H("Summary")
story.append(Paragraph(
    "QA Engineer with 5 years of experience in manual testing of web, mobile "
    "(iOS, Android) and backend (REST API). Owned the testing process of three "
    "services of a corporate application for the Gazprom Group. Skilled in test "
    "design, SQL queries and traffic sniffers. Growing into test automation "
    "(Swift, XCUITest). English C1 — experience on an international project "
    "(Daimler).", body))

story += H("Skills")
for b in [
    "<b>Testing types:</b> functional, regression, smoke, sanity, integration, "
    "exploratory; test design",
    "<b>Platforms:</b> Web, iOS, Android; REST API",
    "<b>Tools:</b> Postman, Swagger, Insomnia, Chrome DevTools, Charles, "
    "3uTools, Git, MyTracker, Xcode",
    "<b>Databases:</b> MySQL (SQL queries: data selection and verification)",
    "<b>Management:</b> Jira, Confluence, Zephyr; mockups — Figma",
    "<b>Methodologies:</b> Agile, Scrum, Kanban",
]:
    story.append(Paragraph(b, bullet, bulletText="•"))

story += H("Work Experience")
story.append(Paragraph(
    "Gazprom ID — Lead QA Specialist / QA Engineer", job))
story.append(Paragraph("October 2022 — March 2026 (3 years 5 months)", gray_small))
story.append(Paragraph(
    "GID app — a corporate application for employees of Gazprom Group "
    "companies.", gray_small))
for b in [
    "Built and ran the testing process for 3 services (Loyalty, Shop, Gazprom "
    "Bonus) in a team of up to 10 people: requirements analysis, planning, "
    "risk and priority assessment",
    "Created and maintained a base of ~500 test cases and checklists (Zephyr); "
    "ensured regular regression testing of the web and mobile versions of the "
    "application (iOS, Android)",
    "Reported and tracked ~200 bug reports: localization, prioritization, fix "
    "verification, retesting",
    "Tested REST APIs (Postman, Swagger, Insomnia); analyzed traffic (Charles, "
    "Chrome DevTools) and database data using SQL queries",
    "Performed smoke and sanity checks in the release cycle; integration "
    "testing of interactions between services",
]:
    story.append(Paragraph(b, bullet, bulletText="•"))

story.append(Paragraph(
    "Deutsche Telekom IT Solutions (ex. T-Systems) — QA Engineer", job))
story.append(Paragraph("April 2021 — August 2022 (1 year 4 months)", gray_small))
for b in [
    "Tested web applications for the international customer Daimler; working "
    "communication in English",
    "Created and maintained test documentation; worked in Jira and Confluence",
]:
    story.append(Paragraph(b, bullet, bulletText="•"))

story.append(Paragraph("Yandex — QA Assessor", job))
story.append(Paragraph("August 2020 — January 2021 (5 months)", gray_small))
story.append(Paragraph(
    "Regression testing of mobile and web applications; bug reporting, work "
    "with traffic sniffers", bullet, bulletText="•"))

story.append(Paragraph("Blogman — Junior QA Engineer", job))
story.append(Paragraph("January 2021 — February 2021", gray_small))
story.append(Paragraph(
    "Manual software testing (web/mobile), design mockup testing in Figma, "
    "task tracking in Jira", bullet, bulletText="•"))

story.append(Paragraph(
    "INTERPROGRESSBANK — Remote Terminal Network Support Specialist", job))
story.append(Paragraph("May 2019 — December 2019 (7 months)", gray_small))
story.append(Paragraph(
    "Terminal network monitoring, log analysis, escalation of errors to "
    "contractors, payment processing in the bank's internal system",
    bullet, bulletText="•"))

story += H("Education & Development")
story.append(Paragraph(
    "<b>Saint Petersburg State Marine Technical University</b> — Master's "
    "degree in Sociology, 2018 (with honors)", body))
story.append(Paragraph(
    "<b>Additional training:</b> SQL courses, HTML/CSS basics, JavaScript "
    "basics", bullet, bulletText="•"))
story.append(Paragraph(
    "<b>Since 2026:</b> test automation — Swift, XCUITest: writing UI "
    "autotests for iOS in a pet project", bullet, bulletText="•"))

story += H("Languages")
story.append(Paragraph("Russian — native • English — C1 • German — B1", body))

story += H("Projects")
story.append(Paragraph(
    f'GitHub portfolio: <link href="{URL}"><font color="#0F4C81">'
    f"{URL_TEXT}</font></link>", bullet, bulletText="•"))
story.append(Paragraph(
    "Learning test automation project: 28 API tests with pytest, UI tests "
    "with XCUITest, CI with GitHub Actions running on every push.", bullet))

buf = io.BytesIO()
doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=48.52, rightMargin=48.52,
                        topMargin=42, bottomMargin=36)
doc.build(story)
buf.seek(0)

import os

src = pikepdf.Pdf.open(SRC)
en = pikepdf.Pdf.open(buf)
src.pages.append(en.pages[0])
src.save("_cv_tmp.pdf")
src.close()
os.replace("_cv_tmp.pdf", DST)
print("saved", DST)
