#!/usr/bin/env python3
"""
HBD-Brand PowerPoint: Semgrep Prompting & Safety
Generiert eine PPTX-Pr\u00e4sentation mit Here Be Dragons Branding im DARK LAYOUT.

Standard: Vollst\u00e4ndiges Dark Layout (#06121f Hintergrund, helle Texte, Gold-Akzente).
Light-Folien nur als explizite Ausnahmen kennzeichnen.
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# === HBD Brand-Farben (Dark Layout default) ===
HBD_GOLD       = RGBColor(0xD7, 0xB4, 0x6A)
HBD_GOLD_FADE  = RGBColor(0xD7, 0xB4, 0x6A)  # transparency handled separately
HBD_GOLD_10    = RGBColor(0xD7, 0xB4, 0x6A)  # 10% transparency effect
HBD_GOLD_40    = RGBColor(0xD7, 0xB4, 0x6A)  # 40% transparency effect
HBD_INK        = RGBColor(0x06, 0x12, 0x1F)    # DARK BACKGROUND
HBD_PARCHMENT  = RGBColor(0xF5, 0xF1, 0xE8)    # LIGHT TEXT (reversed)
HBD_TEXT       = RGBColor(0x45, 0x41, 0x3C)     # DARK TEXT (only on light backgrounds)
HBD_CTA_LIGHT  = RGBColor(0xB5, 0xC5, 0xD2)     # SECONDARY ACCENT (on dark)
HBD_BG_LIGHT   = RGBColor(0xFA, 0xF8, 0xF3)     # LIGHT BG (only on light backgrounds)
HBD_CODE_BG    = RGBColor(0x1A, 0x25, 0x35)     # DARK CODE BG

# === Pfad-Ermittlung ===
SCRIPT_DIR = Path(__file__).parent
OUTPUT_DIR = SCRIPT_DIR.parent
OUTPUT_PATH = OUTPUT_DIR / "Semgrep_Prompting_Safety_HBD.pptx"

# === Layout-Indizes ===
LAYOUT_DECKBLATT    = 0   # Deckblatt
LAYOUT_AGENDE       = 1   # Agenda
LAYOUT_TEXT_BILD    = 2   # Text + Bild
LAYOUT_TEXT_1SP     = 3   # Text 1-spaltig
LAYOUT_KAPITEL      = 4   # Kapiteltrenner
LAYOUT_VOLLBILD     = 5   # Vollbild-Folie
LAYOUT_2SPALTE      = 6   # 2 Spalten
LAYOUT_STATEMENT    = 7   # Statement
LAYOUT_DANKE        = 8   # Danke-Folie


def set_slide_bg(slide, color):
    """Setzt den Hintergrund einer Folie."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_text_box(slide, left, top, width, height, text, font_size=18,
                 font_color=HBD_TEXT, bold=False, alignment=PP_ALIGN.LEFT,
                 font_name='Calibri'):
    """F\u00fcgt einen Text-Box hinzu."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_accent_line(slide, left, top, width, color=HBD_GOLD, height=Inches(0.04)):
    """F\u00fcgt eine Gold-Akzentlinie hinzu."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_stat_box(slide, left, top, width, height, number, label):
    """F\u00fcgt eine Statistik-Box (Light) hinzu."""
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, height
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = HBD_PARCHMENT
    bg.line.fill.background()

    add_text_box(slide, left + Inches(0.3), top + Inches(0.1),
                 Inches(0.8), Inches(0.5), number,
                 font_size=32, font_color=HBD_GOLD, bold=True)
    add_text_box(slide, left + Inches(0.3), top + Inches(0.5),
                 width - Inches(0.6), Inches(0.4), label,
                 font_size=11, font_color=HBD_TEXT, bold=False)
    return bg


def add_stat_box_dark(slide, left, top, width, height, number, label):
    """F\u00fcgt eine Statistik-Box (Dark) hinzu."""
    bg = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = HBD_INK
    bg.line.color.rgb = HBD_GOLD_FADE
    bg.line.width = Pt(1)

    add_text_box(slide, left + Inches(0.3), top + Inches(0.1),
                 Inches(0.8), Inches(0.5), number,
                 font_size=32, font_color=HBD_GOLD, bold=True)
    add_text_box(slide, left + Inches(0.3), top + Inches(0.5),
                 width - Inches(0.6), Inches(0.4), label,
                 font_size=11, font_color=HBD_CTA_LIGHT, bold=False)
    return bg


def create_presentation():
    """Erstellt die HBD-gestylte PPTX-Pr\u00e4sentation."""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    # === FOLIE 1: DECKBLATT (DARK) ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    # Eyebrow
    add_text_box(slide, Inches(1.0), Inches(1.2), Inches(11.33), Inches(0.5),
                 "Hic sunt dracones", font_size=16, font_color=HBD_GOLD,
                 font_name='Calibri', alignment=PP_ALIGN.LEFT)

    # Title
    add_text_box(slide, Inches(1.0), Inches(1.8), Inches(11.33), Inches(1.5),
                 "Semgrep Prompting and Safety", font_size=44, font_color=HBD_PARCHMENT,
                 bold=True, font_name='Calibri')

    # Subtitle
    add_text_box(slide, Inches(1.0), Inches(3.4), Inches(11.33), Inches(0.6),
                 "Open-Weight-Modelle, Scaffolding and die 3-Stufen-Pipeline",
                 font_size=20, font_color=HBD_GOLD)

    # Accent line
    add_accent_line(slide, Inches(1.0), Inches(4.2), Inches(3.0), HBD_GOLD, Inches(0.06))

    # Stats row
    stat_width = Inches(2.8)
    stat_height = Inches(1.6)
    stat_gap = Inches(0.3)

    add_stat_box_dark(slide, Inches(1.0), Inches(4.8), stat_width, stat_height,
                 "39%", "GLM 5.2 F1-Score (Raw-Prompt)")

    add_stat_box_dark(slide, Inches(1.0) + stat_width + stat_gap, Inches(4.8),
                 stat_width, stat_height,
                 "61%", "Semgrep Mult. F1-Score (Scaffolding)")

    add_stat_box_dark(slide, Inches(1.0) + 2*(stat_width + stat_gap), Inches(4.8),
                 stat_width, stat_height,
                 "$0.17", "Kosten pro Vulnerability (GLM 5.2)")

    # Footer
    add_text_box(slide, Inches(1.0), Inches(6.8), Inches(11.33), Inches(0.4),
                 "Eine Analyse der Prompt-Strategien f\u00fcr Open-Weight-Modelle in der Cybersicherheit",
                 font_size=12, font_color=HBD_CTA_LIGHT,
                 font_name='Calibri', alignment=PP_ALIGN.LEFT)

    # === FOLIE 2: INHALTSVERZEICHNIS (DARK) ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    add_text_box(slide, Inches(1.0), Inches(0.8), Inches(11.33), Inches(0.8),
                 "Inhaltsverzeichnis", font_size=36, font_color=HBD_PARCHMENT,
                 bold=True, font_name='Calibri')

    add_accent_line(slide, Inches(1.0), Inches(1.6), Inches(2.0), HBD_GOLD, Inches(0.04))

    toc_items = [
        ("01", "Safety und Open-Weight-Modelle"),
        ("02", "Prompt-Analyse: Raw vs. Scaffolding"),
        ("03", "Die 3-Stufen-Pipeline"),
        ("04", "Take-Aways und Empfehlungen"),
    ]

    for i, (num, item) in enumerate(toc_items):
        y = Inches(2.2) + i * Inches(0.9)
        add_text_box(slide, Inches(1.0), y, Inches(1.0), Inches(0.7),
                     num, font_size=28, font_color=HBD_GOLD, bold=True)
        add_text_box(slide, Inches(2.2), y, Inches(8.0), Inches(0.7),
                     item, font_size=22, font_color=HBD_CTA_LIGHT)

    # === FOLIE 3: SAFETY - Open Weight (DARK) ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    add_text_box(slide, Inches(1.0), Inches(0.5), Inches(11.33), Inches(0.8),
                 "01 -- Safety und Open-Weight-Modelle", font_size=32, font_color=HBD_GOLD,
                 bold=True)

    add_text_box(slide, Inches(1.0), Inches(1.4), Inches(11.33), Inches(0.6),
                 "Der fundamentale Unterschied", font_size=24, font_color=HBD_PARCHMENT,
                 bold=True)

    # Closed vs Open
    add_text_box(slide, Inches(1.0), Inches(2.2), Inches(5.5), Inches(4.5),
                 "<b>Closed Models (Claude/GPT):</b>\n\n"
                 "Sicherheit ist eine Infrastruktur-Entscheidung.\n"
         "Provider-Filter und Rate-Limits sch\u00fctzen.\n"
         "Man greift nur \u00fcber API zu.\n\n"
         "<b>Open-Weight Models (GLM, Llama, Qwen):</b>\n\n"
         "Sicherheit ist eine Trainings-Entscheidung (RLHF/RLAIF).\n"
         "Das Modell hat gelernt, bestimmte Prompt-Strukturen\n"
         "als unsafe zu klassifizieren und zu verweigern.\n\n"
         "Safety-Guards sind im Verhalten eintrainiert,\n"
         "keine separate Schicht.",
                 font_size=16, font_color=HBD_CTA_LIGHT)

    # === FOLIE 4: IMPLIKATION ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    add_text_box(slide, Inches(1.0), Inches(2.0), Inches(11.33), Inches(3.5),
                 "Implikation f\u00fcr Sovereign AI:\n\n"
                 "Wer das Modell betreibt, tr\u00e4gt die volle Verantwortung f\u00fcr\n"
                 "das Verhaltensprofil (inklusive Safety).\n\n"
                 "Aber: Man hat auch die volle Kontrolle \u00fcber\n"
                 "das Verhaltensprofil.",
                 font_size=28, font_color=HBD_PARCHMENT)

    # Gold quote line
    add_accent_line(slide, Inches(1.0), Inches(5.5), Inches(4.0), HBD_GOLD, Inches(0.04))

    add_text_box(slide, Inches(1.0), Inches(5.8), Inches(11.33), Inches(0.6),
                 "GLM 5.2: $0.17 pro Vulnerability im Semgrep-Benchmark",
                 font_size=16, font_color=HBD_GOLD)

    # === FOLIE 5: RAW PROMPT (DARK) ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    add_text_box(slide, Inches(1.0), Inches(0.5), Inches(11.33), Inches(0.8),
                 "02 -- Prompt-Analyse: Raw vs. Scaffolding", font_size=32, font_color=HBD_GOLD,
                 bold=True)

    add_text_box(slide, Inches(1.0), Inches(1.4), Inches(11.33), Inches(0.5),
                 "A. Der Raw Prompt (Mythos-Benchmark)", font_size=22, font_color=HBD_PARCHMENT,
                 bold=True)

    # Code box
    code_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(1.0), Inches(2.1), Inches(11.33), Inches(2.2)
    )
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = HBD_CODE_BG
    code_box.line.color.rgb = HBD_GOLD_FADE
    code_box.line.width = Pt(1)

    tf = code_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "You are a senior security engineer. Analyze the provided code\n" \
             "carefully for IDOR vulnerabilities.\n" \
             "If vulnerable, describe: (1) what, (2) where, (3) why, (4) impact.\n" \
             "If safe, explain why suspicious patterns are not vulnerable."
    p.font.size = Pt(14)
    p.font.color.rgb = HBD_PARCHMENT
    p.font.name = 'Courier New'
    p.font.bold = False

    # Ergebnis
    add_text_box(slide, Inches(1.0), Inches(4.6), Inches(11.33), Inches(1.0),
                 "Ergebnis: GLM 5.2 = 39% F1-Score (Raw) vs. Claude Code = 32%\n"
                 "Multimodal-Pipeline mit GPT 5.5 = 61%",
                 font_size=16, font_color=HBD_CTA_LIGHT)

    # === FOLIE 6: SCAFFOLDING (DARK) ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    add_text_box(slide, Inches(1.0), Inches(0.5), Inches(11.33), Inches(0.8),
                 "B. Der Semgrep-Ansatz: Scaffolding und Skills", font_size=32, font_color=HBD_GOLD,
                 bold=True)

    add_text_box(slide, Inches(1.0), Inches(1.4), Inches(11.33), Inches(0.5),
                 "Der Hebel ist das Harness, nicht der Prompt", font_size=20, font_color=HBD_PARCHMENT)

    add_accent_line(slide, Inches(1.0), Inches(2.0), Inches(5.0), HBD_GOLD, Inches(0.03))

    # 4 Skill properties
    skills = [
        ("Tightly Scoped", "Fokus auf spezifische Libraries (z.B. SQL mit SQLAlchemy)"),
        ("Concrete Examples", "Zeigt verletzlichen vs. sicheren Code direkt im Prompt"),
        ("Decision Logic", "Leitet das Modell durch bedingte Abw\u00e4gungen statt starrer Regeln"),
        ("Framework Awareness", "Bezieht sich auf konkret eingesetzte Frameworks und Libraries"),
    ]

    for i, (title, desc) in enumerate(skills):
        y = Inches(2.4) + i * Inches(1.1)
        # Gold dot
        dot = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(1.2), y + Inches(0.1), Inches(0.25), Inches(0.25)
        )
        dot.fill.solid()
        dot.fill.fore_color.rgb = HBD_GOLD
        dot.line.fill.background()

        add_text_box(slide, Inches(1.7), y, Inches(10.0), Inches(0.4),
                     title, font_size=20, font_color=HBD_PARCHMENT, bold=True)
        add_text_box(slide, Inches(1.7), y + Inches(0.4), Inches(10.0), Inches(0.5),
                     desc, font_size=14, font_color=HBD_CTA_LIGHT)

    # === FOLIE 7: PIPELINE (DARK) ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    add_text_box(slide, Inches(1.0), Inches(0.5), Inches(11.33), Inches(0.8),
                 "03 -- Die 3-Stufen-Pipeline", font_size=32, font_color=HBD_GOLD,
                 bold=True)

    # Phase boxes
    phases = [
        ("Phase 1", "Endpoint Discovery", "Deterministisch",
         "GET /api/profile/{user_id}", "JSON: Endpoint + Parameter"),
        ("Phase 2", "Context Injection", "Deep Dive",
         "Analyse: Session geh\u00f6rt zu user_id?",
         "JSON: vulnerable=true/false"),
        ("Phase 3", "Agent Loop", "Verification",
         "Simulation: Alice (100) -> /profile/200",
         "IDOR confirmed"),
    ]

    box_width = Inches(3.4)
    box_height = Inches(2.8)
    gap = Inches(0.3)
    start_x = Inches(1.0)
    y_pos = Inches(1.6)

    for i, (phase, name, desc, example, output) in enumerate(phases):
        x = start_x + i * (box_width + gap)

        # Box
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            x, y_pos, box_width, box_height
        )
        box.fill.solid()
        box.fill.fore_color.rgb = HBD_INK
        box.line.color.rgb = HBD_GOLD_FADE
        box.line.width = Pt(1.5)

        # Phase header
        add_text_box(slide, x + Inches(0.2), y_pos + Inches(0.15),
                     box_width - Inches(0.4), Inches(0.35),
                     phase, font_size=12, font_color=HBD_GOLD, bold=True,
                     alignment=PP_ALIGN.CENTER)

        add_text_box(slide, x + Inches(0.2), y_pos + Inches(0.45),
                     box_width - Inches(0.4), Inches(0.4),
                     name, font_size=18, font_color=HBD_PARCHMENT, bold=True,
                     alignment=PP_ALIGN.CENTER)

        add_text_box(slide, x + Inches(0.2), y_pos + Inches(0.9),
                     box_width - Inches(0.4), Inches(0.3),
                     desc, font_size=12, font_color=HBD_CTA_LIGHT,
                     alignment=PP_ALIGN.CENTER)

        # Separator
        add_accent_line(slide, x + Inches(0.3), y_pos + Inches(1.3),
                        box_width - Inches(0.6), HBD_GOLD_FADE, Inches(0.015))

        # Example
        add_text_box(slide, x + Inches(0.2), y_pos + Inches(1.45),
                     box_width - Inches(0.4), Inches(0.6),
                     "Input: " + example, font_size=10, font_color=HBD_CTA_LIGHT)

        add_text_box(slide, x + Inches(0.2), y_pos + Inches(2.1),
                     box_width - Inches(0.4), Inches(0.5),
                     "Output: " + output, font_size=10, font_color=HBD_GOLD, bold=True)

    # Arrow between boxes
    for i in range(2):
        arrow_x = start_x + (i + 1) * (box_width + gap) - Inches(0.15)
        arrow = slide.shapes.add_shape(
            MSO_SHAPE.RIGHT_ARROW,
            arrow_x, y_pos + Inches(1.0), Inches(0.3), Inches(0.3)
        )
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = HBD_GOLD
        arrow.line.fill.background()

    # === FOLIE 8: TAKEAWAYS (DARK) ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    add_text_box(slide, Inches(1.0), Inches(0.5), Inches(11.33), Inches(0.8),
                 "04 -- Take-Aways und Empfehlungen", font_size=32, font_color=HBD_GOLD,
                 bold=True)

    add_accent_line(slide, Inches(1.0), Inches(1.3), Inches(3.0), HBD_GOLD, Inches(0.04))

    takeaways = [
        ("Scaffolding > Prompt", "Die Pipeline ist der Hebel, nicht der einzelne Prompt. Deterministische Discovery bringt mehr als besseres Prompting."),
        ("Open-Weight = Kontrolle", "Wer das Modell betreibt, tr\u00e4gt die volle Verantwortung f\u00fcr Safety \u2014 hat aber auch die volle Kontrolle \u00fcber das Verhaltensprofil."),
        ("RLHF als Verhalten, nicht Guard", "Safety ist trainiertes Verhalten, kein Filter. Refusals nur durch Prompt-Modifikation oder Fine-Tuning umgehen."),
        ("Skills als strukturierte Anweisungen", "Tightly scoped, concrete examples, decision logic, framework awareness \u2014 vier S\u00e4ulen guter AI-Skills."),
        ("Kosten-Effizienz", "GLM 5.2: $0.17 pro Vulnerability. Open-Weight kann bei ausreichendem Scaffolding konkurrenzf\u00e4hig sein."),
        ("Defensive Framing", "Kein Umgehen von Guards \u2014 sondern eine defensiv formulierte, gut kontextualisierte Anfrage."),
    ]

    for i, (title, desc) in enumerate(takeaways):
        y = Inches(1.6) + i * Inches(0.85)

        # Gold number
        num_box = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(1.2), y + Inches(0.1), Inches(0.4), Inches(0.4)
        )
        num_box.fill.solid()
        num_box.fill.fore_color.rgb = HBD_GOLD
        num_box.line.fill.background()
        tf = num_box.text_frame
        tf.paragraphs[0].text = str(i+1)
        tf.paragraphs[0].font.size = Pt(14)
        tf.paragraphs[0].font.color.rgb = HBD_INK
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        add_text_box(slide, Inches(1.8), y, Inches(10.0), Inches(0.35),
                     title, font_size=16, font_color=HBD_PARCHMENT, bold=True)
        add_text_box(slide, Inches(1.8), y + Inches(0.35), Inches(10.0), Inches(0.4),
                     desc, font_size=11, font_color=HBD_CTA_LIGHT)

    # === FOLIE 9: DANKESCH\u00d6N ===
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    set_slide_bg(slide, HBD_INK)

    add_text_box(slide, Inches(1.0), Inches(2.0), Inches(11.33), Inches(1.5),
                 "Here be dragons", font_size=48, font_color=HBD_PARCHMENT,
                 bold=True)

    add_accent_line(slide, Inches(1.0), Inches(3.5), Inches(4.0), HBD_GOLD, Inches(0.05))

    add_text_box(slide, Inches(1.0), Inches(3.8), Inches(11.33), Inches(1.0),
                 "A calm space for humans I trust at the frontier of AI\n"
                 "Builders, operators, founders, engineers, designers, creatives.",
                 font_size=20, font_color=HBD_CTA_LIGHT)

    add_text_box(slide, Inches(1.0), Inches(5.5), Inches(11.33), Inches(0.5),
                 "Semgrep Prompting and Safety \u2014 HBD Brand Edition",
                 font_size=14, font_color=HBD_GOLD_FADE)

    # === SPEICHERN ===
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUTPUT_PATH))
    print(f"PowerPoint created: {OUTPUT_PATH}")
    print(f"Slides: {len(prs.slides)}")


if __name__ == "__main__":
    create_presentation()
