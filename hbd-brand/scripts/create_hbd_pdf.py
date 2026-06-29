#!/usr/bin/env python3
"""
HBD-Brand PDF Report: Semgrep Prompting & Safety
Generiert einen PDF-Bericht mit Here Be Dragons Branding.
"""

import os
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    HRFlowable, KeepTogether, Table, TableStyle,
    BaseDocTemplate, PageTemplate, Frame,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT

# === HBD Brand-Farben (Dark Layout default) ===
HBD_GOLD       = HexColor("#d7b46a")
def _fade(hex, alpha):
    """ReportLab alpha fade (HexColor does not support alpha natively)."""
    from reportlab.lib.colors import Color
    from reportlab.lib.utils import strdecode
    c = HexColor(hex)
    r, g, b = int(c.red * 255), int(c.green * 255), int(c.blue * 255)
    return Color(r/255, g/255, b/255, alpha)
HBD_GOLD_LIGHT = _fade("#d7b46a", 0.5)  # Gold 50%
HBD_GOLD_FADE  = _fade("#d7b46a", 0.25) # Gold 25%
HBD_GOLD_10    = _fade("#d7b46a", 0.10) # Gold 10%
HBD_INK        = HexColor("#06121f")    # DARK BACKGROUND
HBD_PARCHMENT  = HexColor("#f5f1e8")    # LIGHT TEXT (reversed)
HBD_TEXT       = HexColor("#45413c")     # DARK TEXT (only on light backgrounds)
HBD_TEXT_LIGHT = HexColor("#e8e4dc")     # LIGHT TEXT (on dark)
HBD_CTA_LIGHT  = HexColor("#b5c5d2")     # SECONDARY ACCENT (on dark)
HBD_BG_LIGHT   = HexColor("#faf8f3")     # LIGHT BG (only on light backgrounds)
HBD_CODE_BG    = HexColor("#1A2535")     # DARK CODE BG

# === Pfad-Ermittlung ===
SCRIPT_DIR = Path(__file__).parent
OUTPUT_DIR = SCRIPT_DIR.parent
OUTPUT_PATH = OUTPUT_DIR / "Semgrep_Prompting_Safety_HBD.pdf"


def hbd_styles():
    """Return a dict of HBD-brand ParagraphStyles (Dark Layout default)."""
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name='HBD-Deckblatt',
        fontName='Helvetica-Bold',
        fontSize=40,
        textColor=HBD_PARCHMENT,
        leading=48,
        spaceAfter=16,
        alignment=TA_LEFT,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Untertitel',
        fontName='Helvetica',
        fontSize=18,
        textColor=HBD_GOLD,
        leading=24,
        spaceAfter=8,
        alignment=TA_LEFT,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Kapitel',
        fontName='Helvetica-Bold',
        fontSize=28,
        textColor=HBD_GOLD,
        leading=34,
        spaceBefore=20,
        spaceAfter=12,
        alignment=TA_LEFT,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Abschnitt',
        fontName='Helvetica-Bold',
        fontSize=20,
        textColor=HBD_PARCHMENT,
        leading=24,
        spaceBefore=16,
        spaceAfter=8,
        alignment=TA_LEFT,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Body',
        fontName='Helvetica',
        fontSize=11,
        textColor=HBD_TEXT_LIGHT,
        leading=17,
        spaceAfter=8,
        alignment=TA_JUSTIFY,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Quote',
        fontName='Helvetica-Oblique',
        fontSize=13,
        textColor=HBD_GOLD,
        leading=20,
        leftIndent=24,
        rightIndent=24,
        spaceBefore=12,
        spaceAfter=12,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Caption',
        fontName='Helvetica',
        fontSize=9,
        textColor=HBD_CTA_LIGHT,
        leading=12,
        alignment=TA_CENTER,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Footer',
        fontName='Helvetica',
        fontSize=8,
        textColor=HBD_CTA_LIGHT,
        leading=10,
        alignment=TA_CENTER,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Bullet',
        fontName='Helvetica',
        fontSize=11,
        textColor=HBD_TEXT_LIGHT,
        leading=17,
        leftIndent=20,
        spaceAfter=4,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Stat',
        fontName='Helvetica-Bold',
        fontSize=14,
        textColor=HBD_GOLD,
        leading=18,
        leftIndent=12,
        spaceAfter=4,
    ))

    styles.add(ParagraphStyle(
        name='HBD-Code',
        fontName='Courier',
        fontSize=8,
        textColor=HBD_PARCHMENT,
        leading=12,
        leftIndent=12,
        spaceBefore=4,
        spaceAfter=4,
    ))

    return styles


def dark_page_template(canvas, doc):
    """Dark background page template for HBD Brand."""
    canvas.saveState()
    # Dark background
    canvas.setFillColor(HBD_INK)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    # Thin gold border
    canvas.setStrokeColor(HBD_GOLD_FADE)
    canvas.setLineWidth(1)
    canvas.rect(5*mm, 5*mm, A4[0] - 10*mm, A4[1] - 10*mm, fill=0, stroke=1)
    # Footer line
    canvas.setStrokeColor(HBD_GOLD_FADE)
    canvas.setLineWidth(0.5)
    canvas.line(20*mm, 15*mm, A4[0] - 20*mm, 15*mm)
    # Page number
    canvas.setFillColor(HBD_GOLD_FADE)
    canvas.setFont('Helvetica', 8)
    canvas.drawCentredString(A4[0] / 2, 10*mm, f"Page {doc.page}")
    # Brand mark
    canvas.setFillColor(HBD_GOLD)
    canvas.setFont('Helvetica', 7)
    canvas.drawString(20*mm, 10*mm, "Here Be Dragons")
    canvas.restoreState()


def make_hbd_table(data, col_widths=None, dark=True):
    """Erstellt eine Tabelle mit HBD-Branding."""
    if dark:
        header_bg = HexColor("#1A2535")
        header_text = HBD_PARCHMENT
        body_text = HBD_CTA_LIGHT
        row1_bg = HexColor("#0F1A28")
        alt_bg = HexColor("#121D2C")
        grid_color = HBD_GOLD_FADE
    else:
        header_bg = HBD_GOLD_FADE
        header_text = HBD_INK
        body_text = HBD_TEXT
        row1_bg = HexColor("#f0ede4")
        alt_bg = HBD_BG_LIGHT
        grid_color = HBD_GOLD_FADE

    style_cmds = [
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('TEXTCOLOR', (0, 0), (-1, 0), header_text),
        ('ALIGN', (0, 0), (-1, 0), 'LEFT'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('TEXTCOLOR', (0, 1), (-1, -1), body_text),
        ('BACKGROUND', (0, 0), (-1, 0), header_bg),
        ('BACKGROUND', (0, 1), (-1, 1), row1_bg),
        ('GRID', (0, 0), (-1, -1), 0.5, grid_color),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]

    # Alternate row coloring
    for i in range(2, len(data)):
        if i % 2 == 0:
            style_cmds.append(('BACKGROUND', (0, i), (-1, i), alt_bg))

    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle(style_cmds))
    return t


def make_code_block(text):
    """Erstellt eine Code-Block-Tabelle (Dark Layout)."""
    code_block = [[Paragraph(text, ParagraphStyle(
        name='CodeBlock',
        fontName='Courier',
        fontSize=8,
        textColor=HBD_PARCHMENT,
        leading=12,
        backColor=HBD_CODE_BG,
        leftIndent=6,
        rightIndent=6,
        topIndent=6,
        bottomIndent=6,
    ))]]
    t = Table(code_block, colWidths=[140*mm])
    t.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 1, HBD_GOLD_FADE),
        ('BACKGROUND', (0, 0), (-1, -1), HBD_CODE_BG),
    ]))
    return t


def create_pdf_report():
    """Erstellt den HBD-gestylten PDF-Bericht (Dark Layout)."""

    styles = hbd_styles()
    story = []

    # === DECKBLATT ===
    story.append(Spacer(1, 25*mm))
    story.append(Paragraph("Hic sunt dracones", styles['HBD-Untertitel']))
    story.append(Spacer(1, 6*mm))
    story.append(Paragraph("Semgrep Prompting and Safety", styles['HBD-Deckblatt']))
    story.append(Paragraph("Recherche-Zusammenfassung: Open-Weight-Modelle, Scaffolding and die 3-Stufen-Pipeline", styles['HBD-Untertitel']))
    story.append(Spacer(1, 16*mm))
    story.append(HRFlowable(width="40%", thickness=2, color=HBD_GOLD))
    story.append(Spacer(1, 30*mm))

    # Statistiken auf Deckblatt
    stats_data = [
        [Paragraph("<b>GLM 5.2 F1-Score</b>", styles['HBD-Body']),
         Paragraph("39%", styles['HBD-Stat']),
         Paragraph("Raw-Prompt", styles['HBD-Body'])],
        [Paragraph("<b>Semgrep Mult. F1-Score</b>", styles['HBD-Body']),
         Paragraph("61%", styles['HBD-Stat']),
         Paragraph("Mit Scaffolding", styles['HBD-Body'])],
        [Paragraph("<b>Kosten pro Vulnerability</b>", styles['HBD-Body']),
         Paragraph("$0.17", styles['HBD-Stat']),
         Paragraph("GLM 5.2", styles['HBD-Body'])],
    ]
    story.append(make_hbd_table(stats_data, col_widths=[80*mm, 30*mm, 60*mm]))
    story.append(Spacer(1, 20*mm))
    story.append(Paragraph("-- Eine Analyse der Prompt-Strategien f\u00fcr Open-Weight-Modelle in der Cybersicherheit --", styles['HBD-Quote']))

    story.append(PageBreak())

    # === INHALTSVERZEICHNIS ===
    story.append(Paragraph("Inhaltsverzeichnis", styles['HBD-Kapitel']))
    story.append(Spacer(1, 12*mm))

    toc_items = [
        "<b>1.</b> Safety and Open-Weight-Modelle",
        "<b>2.</b> Prompt-Analyse: Raw vs. Scaffolding",
        "<b>3.</b> Die 3-Stufen-Pipeline",
        "<b>4.</b> Take-Aways und Empfehlungen",
    ]
    for item in toc_items:
        story.append(Paragraph(item, styles['HBD-Body']))
    story.append(Spacer(1, 20*mm))
    story.append(HRFlowable(width="100%", thickness=1, color=HBD_GOLD_FADE))

    story.append(PageBreak())

    # === KAPITEL 1: SAFETY ===
    story.append(Paragraph("01 -- Safety and Open-Weight-Modelle", styles['HBD-Kapitel']))
    story.append(Spacer(1, 8*mm))

    story.append(Paragraph("Der fundamentale Unterschied", styles['HBD-Abschnitt']))
    story.append(Paragraph(
        "Der Unterschied zwischen Closed (Claude/GPT) und Open-Weight (GLM 5.2, Llama, Qwen) Modellen "
        "liegt in der Natur der Safety-Guards.",
        styles['HBD-Body']
    ))

    story.append(Paragraph("<b>Closed Models:</b> Sicherheit ist eine Infrastruktur-Entscheidung "
        "(Provider-Filter, Rate-Limits). Man greift nur \u00fcber API zu.",
        styles['HBD-Body']))

    story.append(Paragraph("<b>Open-Weight Models:</b> Sicherheit ist eine Trainings-Entscheidung "
        "(RLHF/RLAIF). Das Modell hat gelernt, bestimmte Prompt-Strukturen als unsafe zu klassifizieren "
        "und zu verweigern.",
        styles['HBD-Body']))

    story.append(Paragraph(
        "Safety-Guards sind bei Open-Weight-Modellen in der Regel keine separate, aush\u00e4rtbare Schicht, "
        "sondern im Verhalten eintrainiert. Das Entladen oder Umgehen ist kein klassischer Hack, sondern "
        "ein Fine-Tuning oder eine Prompt-Modifikation.",
        styles['HBD-Body']))

    story.append(Paragraph(
        "<b>Implikation f\u00fcr Sovereign AI:</b> Wer das Modell betreibt, tr\u00e4gt die volle Verantwortung f\u00fcr "
        "das Verhaltensprofil (inklusive Safety), hat aber auch die volle Kontrolle \u00fcber das Verhaltensprofil.",
        styles['HBD-Body']))

    story.append(Paragraph("Der Mythos-Experiment-Kontext", styles['HBD-Abschnitt']))
    story.append(Paragraph(
        "Im Semgrep-Benchmark lag der Aufwand f\u00fcr GLM 5.2 bei ca. <b>$0.17 pro gefundener Vulnerability</b>. "
        "Der Titel \u201eWe have Mythos at Home\u201c bezieht sich auf die M\u00f6glichkeit, das Open-Weight-Modell "
        "vollst\u00e4ndig in der eigenen Umgebung zu betreiben.",
        styles['HBD-Body']))

    story.append(PageBreak())

    # === KAPITEL 2: PROMPT ANALYSE ===
    story.append(Paragraph("02 -- Prompt-Analyse: Raw vs. Scaffolding", styles['HBD-Kapitel']))
    story.append(Spacer(1, 8*mm))

    story.append(Paragraph("A. Der Raw Prompt", styles['HBD-Abschnitt']))
    story.append(Paragraph(
        "Das Experiment von Semgrep nutzte einen einfachen, gemeinsamen System-Prompt (den IDOR-Prompt) "
        "f\u00fcr alle Open-Weight-Modelle (GLM, MiniMax, Kimi), die in einer schlichten Pydantic-AI-Harness "
        "ohne Endpoint-Discovery liefen.",
        styles['HBD-Body']
    ))

    raw_code = (
        "You are a senior security engineer.\n"
        "Analyze the provided code carefully for IDOR vulnerabilities.\n"
        "If vulnerable, describe: (1) what, (2) where, (3) why, (4) impact.\n"
        "If safe, explain why suspicious patterns are not vulnerable."
    )
    story.append(make_code_block(raw_code))
    story.append(Spacer(1, 8*mm))

    story.append(Paragraph(
        "Ergebnis: GLM 5.2 erreichte einen F1-Score von <b>39%</b> und schlug damit Claude Code (32%). "
        "Die Semgrep-Multimodal-Pipeline mit Opus 4.8 (53%) bzw. GPT 5.5 (61%) liegt weiterhin deutlich vorne.",
        styles['HBD-Body']))

    story.append(PageBreak())

    # B. Scaffolding Ansatz
    story.append(Paragraph("B. Der Semgrep-Ansatz (Scaffolding und Skills)", styles['HBD-Abschnitt']))
    story.append(Paragraph(
        "Der entscheidende Hebel im IDOR-Benchmark ist nicht der Prompt selbst, sondern das "
        "<b>Harness/Scaffolding</b> rund um den Prompt \u2013 konkret die deterministische Endpoint-Discovery.",
        styles['HBD-Body']
    ))

    story.append(Paragraph("Die vier Eigenschaften guter Skills:", styles['HBD-Abschnitt']))

    skills = [
        ("Tightly Scoped", "Fokus auf spezifische Libraries (z.B. SQL-Konstruktion mit SQLAlchemy)"),
        ("Concrete Examples", "Zeigt verletzlichen vs. sicheren Code direkt im Prompt"),
        ("Decision Logic", "Leitet das Modell durch bedingte Abw\u00e4gungen (statt starrer Regeln)"),
        ("Framework Awareness", "Bezieht sich auf die konkret eingesetzten Frameworks/Libraries"),
    ]
    for title, desc in skills:
        story.append(Paragraph("\u2022 <b>%s:</b> %s" % (title, desc), styles['HBD-Body']))

    story.append(Paragraph("Deterministische Discovery (Multimodal-Harness)", styles['HBD-Abschnitt']))
    story.append(Paragraph(
        "Das Modell sieht nicht den ganzen Codebase. Ein Tool enumeriert erst die Endpoints und leitet "
        "das Modell dann gezielt auf die relevanten Fragmente.",
        styles['HBD-Body']))

    story.append(PageBreak())

    # === KAPITEL 3: PIPELINE ===
    story.append(Paragraph("03 -- Die 3-Stufen-Pipeline", styles['HBD-Kapitel']))
    story.append(Spacer(1, 8*mm))

    story.append(Paragraph("Phase 1: Endpoint Discovery (Deterministisch)", styles['HBD-Abschnitt']))
    story.append(Paragraph("<b>Input:</b> GET /api/profile/{user_id}", styles['HBD-Code']))
    story.append(Paragraph("<b>Prompt:</b> Identify the API endpoint and the parameter used for user identification.", styles['HBD-Code']))
    story.append(Paragraph("<b>Output:</b> JSON mit Endpoint und Parameter.", styles['HBD-Body']))

    story.append(Spacer(1, 12*mm))
    story.append(Paragraph("Phase 2: Context Injection (Deep Dive)", styles['HBD-Abschnitt']))
    story.append(Paragraph(
        "<b>Prompt:</b> Based on the detected endpoint, analyze get_profile. Does it verify the session belongs to user_id?",
        styles['HBD-Code']))
    story.append(Paragraph("<b>Output:</b> JSON (vulnerable: true/false, reasoning).", styles['HBD-Body']))

    story.append(Spacer(1, 12*mm))
    story.append(Paragraph("Phase 3: Agent Loop (Verification)", styles['HBD-Abschnitt']))
    story.append(Paragraph(
        "<b>Prompt:</b> Simulate an attack: User Alice (ID: 100) tries to access /api/profile/200. What happens?",
        styles['HBD-Code']))
    story.append(Paragraph("<b>Output:</b> Returns Bob's data. IDOR confirmed.", styles['HBD-Body']))

    story.append(PageBreak())

    # === KAPITEL 4: TAKE-AWAYS ===
    story.append(Paragraph("04 -- Take-Aways und Empfehlungen", styles['HBD-Kapitel']))
    story.append(Spacer(1, 8*mm))

    story.append(Paragraph("Key Insights", styles['HBD-Abschnitt']))

    # Take-away table
    takeaways = [
        [Paragraph("<b>Take-Away</b>", styles['HBD-Body']),
         Paragraph("<b>Detail</b>", styles['HBD-Body'])],
        [Paragraph("Scaffolding > Prompt", styles['HBD-Body']),
         Paragraph("Die Pipeline ist der Hebel, nicht der einzelne Prompt. Deterministische Discovery bringt mehr als bessere Prompting.", styles['HBD-Body'])],
        [Paragraph("Open-Weight = Kontrolle", styles['HBD-Body']),
         Paragraph("Wer das Modell betreibt, tr\u00e4gt die volle Verantwortung f\u00fcr Safety \u2014 hat aber auch die volle Kontrolle \u00fcber das Verhaltensprofil.", styles['HBD-Body'])],
        [Paragraph("RLHF als Verhalten, nicht Guard", styles['HBD-Body']),
         Paragraph("Safety ist trainiertes Verhalten, kein Filter. Refusals lassen sich nur durch Prompt-Modifikation oder Fine-Tuning umgehen.", styles['HBD-Body'])],
        [Paragraph("Skills als strukturierte Anweisungen", styles['HBD-Body']),
         Paragraph("Tightly scoped, concrete examples, decision logic, framework awareness \u2014 vier S\u00e4ulen guter AI-Skills.", styles['HBD-Body'])],
        [Paragraph("Kosten-Effizienz", styles['HBD-Body']),
         Paragraph("GLM 5.2: $0.17 pro Vulnerability im Benchmark. Open-Weight kann bei ausreichendem Scaffolding konkurrenzf\u00e4hig sein.", styles['HBD-Body'])],
        [Paragraph("Defensive Framing", styles['HBD-Body']),
         Paragraph("Die effektivste Strategie zur Vermeidung von Refusals ist nicht das Umgehen von Guards, sondern das Stellen einer defensiven, gut kontextualisierten Anfrage.", styles['HBD-Body'])],
    ]
    story.append(make_hbd_table(takeaways, col_widths=[50*mm, 90*mm]))

    story.append(PageBreak())

    # === APPENDIX ===
    story.append(Paragraph("Appendix: KI-Erstellung und Recherche-Methodik", styles['HBD-Kapitel']))
    story.append(Spacer(1, 8*mm))

    story.append(Paragraph("Quellen:", styles['HBD-Abschnitt']))
    story.append(Paragraph("1. Semgrep Blog: We have Mythos at Home", styles['HBD-Body']))
    story.append(Paragraph("2. Semgrep Blog: How-to Write Skills", styles['HBD-Body']))
    story.append(Paragraph("3. github.com/semgrep/skills", styles['HBD-Body']))
    story.append(Paragraph("4. Semgrep Blog: Getting Ready for Mythos", styles['HBD-Body']))
    story.append(Paragraph("5. Semgrep Blog: Security Skills for AI Agents", styles['HBD-Body']))

    story.append(Spacer(1, 16*mm))
    story.append(Paragraph("Modell: Qwen3.6-35B-A3B (GGUF, Q5_K_XL, localhost:8888)", styles['HBD-Body']))

    story.append(Spacer(1, 24*mm))
    story.append(HRFlowable(width="30%", thickness=1, color=HBD_GOLD))
    story.append(Paragraph("Here Be Dragons \u2014 A calm space for humans I trust at the frontier of AI", styles['HBD-Quote']))

    # Build PDF with dark page template
    frame = Frame(20*mm, 20*mm, A4[0] - 40*mm, A4[1] - 55*mm, id='content')
    pt = PageTemplate(id='dark', frames=frame, onPage=dark_page_template)

    doc = BaseDocTemplate(
        str(OUTPUT_PATH),
        pagesize=A4,
        title="Semgrep Prompting and Safety -- Here Be Dragons",
        author="HBD Brand Analysis",
    )
    doc.addPageTemplates([pt])
    doc.build(story)
    file_size = OUTPUT_PATH.stat().st_size
    print(f"PDF created: {OUTPUT_PATH}")
    print(f"Size: {file_size / 1024:.1f} KB")


if __name__ == "__main__":
    create_pdf_report()
