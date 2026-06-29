---
name: hbd-brand
description: Applies Here Be Dragons' official brand colors, typography, and aesthetic to PowerPoint presentations and PDF reports. Use it for HBD-branded artifacts, frontier AI content, or calm contemplative design. Keywords include Here Be Dragons, HBD, dragon, frontier AI, calm design, parchment, gold accent, contemplative.
license: See LICENSE.txt in repository
---

# Here Be Dragons Brand Styling

## ⚠️ Wichtig: Workspace-Regel

**NIEMALS** temporäre Dateien im Skills-Verzeichnis ablegen!

Alle generierten Dateien (Bilder, Scripts, Präsentationen, PDFs) müssen im **Content-Verzeichnis** gespeichert werden:

| Dateityp | Speicherort | Beispiel |
|----------|-------------|----------|
| Heruntergeladene Bilder | `<content-dir>/images/` | `/project/docs/images/` |
| Generierte PowerPoints | `<content-dir>/` | `/project/docs/Presentation.pptx` |
| Generierte PDFs | `<content-dir>/` | `/project/docs/Report.pdf` |
| Erstellte Scripts | `<content-dir>/` | `/project/docs/create_report.py` |

## Overview

To access Here Be Dragons' official brand identity and style resources, use this skill.

**Keywords**: Here Be Dragons, HBD, dragon, frontier AI, calm design, contemplative, parchment, gold, cartography, frontier, AI responsibility

**Source**: Based on analysis of https://here-be-dragons.ai (June 2026)

## Brand Identity

### Philosophy

> *"Here be dragons — Hic sunt dracones — comes from early cartography: a mark drawn near the edge of the known world. It became a metaphor for terrain where the map grows thin, the risks are real, and curiosity only works with humility."*

The HBD brand embodies **calm clarity at the frontier** — a space for builders, operators, founders, engineers, designers, and creatives who are thinking clearly about technology and responsibility.

### Color Palette

#### Theme Colors (Dark Layout — Primary)

> **Standard: Vollständiges Dark Layout.** `HBD_INK` (#06121f) als Seitenhintergrund, helle Texte, Gold-Akzente. Light-Folien nur als explizite Ausnahmen kennzeichnen.

| Theme Role | Hex | RGB | Verwendung |
|-------------|-----|-----|------------|
| **HBD_GOLD** (accent) | `#d7b46a` | (215, 180, 106) | Primärer Akzent, Highlights, Gold, Drachen-Motiv |
| **HBD_INK** (base) | `#06121f` | (6, 18, 31) | **Seitenhintergrund (Dark)**, Header-Footer, Box-Füllung |
| **HBD_PARCHMENT** (text) | `#f5f1e8` | (245, 241, 232) | **Primärer Text (hellig umgekehrt)**, Überschriften auf Dark |
| **HBD_TEXT_LIGHT** | `#e8e4dc` | (232, 228, 220) | Sekundärer Text auf dunklem Grund, Body |
| **HBD_CTA_LIGHT** | `#b5c5d2` | (181, 197, 210) | Sekundäre Akzente, Rahmen, Fließtext auf Dark |
| **HBD_CODE_BG** | `#1A2535` | (26, 37, 53) | Code-Blöcke auf Dark |

#### Light Mode (explizite Ausnahme, nicht Default)

| Theme Role | Hex | RGB | Verwendung |
|-------------|-----|-----|------------|
| **HBD_PARCHMENT** (bg) | `#f5f1e8` | (245, 241, 232) | Seitenhintergrund (Light), Cards |
| **HBD_TEXT** | `#45413c` | (69, 65, 60) | Fließtext, Body auf Light |
| **HBD_INK** | `#06121f` | (6, 18, 31) | Überschriften auf Light |

#### Farb-Kurzreferenz für Scripts

```python
# ── Here Be Dragons Theme-Farben ──
HBD_GOLD       = "#d7b46a"     # Gold, Akzent, Drachen-Motiv
HBD_INK        = "#06121f"     # Near-black, Text, Header-Footer
HBD_PARCHMENT  = "#f5f1e8"     # Hintergrund, Pergament, Cards
HBD_TEXT       = "#45413c"     # Fließtext, Body
HBD_TEXT_LIGHT = "#e8e4dc"     # Text auf dunklem Grund
HBD_CTA_LIGHT  = "#b5c5d2"     # Sekundäre Akzente, Rahmen
```

#### Gold-Tönungen (Transparenz-Varianten)

| Tönung | Hex | Alpha | Verwendung |
|--------|-----|-------|------------|
| Gold 10% | `#d7b46a1a` | 10% | Dezente Linien, Hintergrund |
| Gold 25% | `#d7b46a40` | 25% | Subtile Akzente |
| Gold 40% | `#d7b46a66` | 40% | Trennlinien, Unterstreichungen |
| Gold 50% | `#d7b46a80` | 50% | Dekorative Elemente |
| Gold 60% | `#d7b46a99` | 60% | Hover-Effekte |
| Gold 80% | `#d7b46ae6` | 80% | Sichtbare Akzente |
| Gold 100% | `#d7b46acc` | 100% | Hauptakzent |

### Typography

#### Font Scheme

| Rolle | Schriftart | Fallback | Gewicht | Zeilenhöhe |
|-------|-----------|----------|---------|------------|
| **Heading** | Cormorant Garamond | Georgia, Times New Roman, serif | 400 (Regular) | 1.0 |
| **Body** | Inter | system-ui, -apple-system, sans-serif | 400 | 1.65 |
| **Mono** | ui-monospace | SFMono-Regular, Menlo, monospace | 400 | 1.5 |
| **Eyebrow** | Inter | system-ui, sans-serif | 400 | 1.25 |

#### Typography-Hierarchie für Folien/Dokumente (Dark Layout default)

| Element | Font | Größe (PPTX) | Größe (PDF pt) | Farbe |
|---------|------|-------------|----------------|-------|
| Deckblatt-H1 | Cormorant Garamond | 44–56pt | 32–40pt | `#f5f1e8` (Parchment) |
| Kapitel-H2 | Cormorant Garamond | 32–40pt | 24–30pt | `#d7b46a` (Gold) |
| Abschnitt-H3 | Cormorant Garamond | 24–28pt | 18–22pt | `#f5f1e8` (Parchment) |
| Subheadline | Inter Medium | 16–18pt | 13–14pt | `#d7b46a` (Gold) |
| Body Text | Inter Regular | 14–16pt | 11–13pt | `#e8e4dc` (Text Light) |
| Bullet Points | Inter Regular | 14pt | 11pt | `#e8e4dc` (Text Light) |
| Caption/Footnote | Inter Regular | 10–11pt | 8–9pt | `#b5c5d2` (CTA Light) |
| Epigraph/Quote | Cormorant Garamond *Italic* | 16–18pt | 12–14pt | `#d7b46a80` (Gold 50%) |

## Brand Voice & Messaging

### Taglines & Slogans

- **Primary**: "Where the map grows thin"
- **Motto**: "Hic sunt dracones"
- **Mission**: "A calm space for humans I trust at the frontier of AI"
- **Audience**: "Builders, operators, founders, engineers, designers, creatives. Friends with clear minds, thinking about technology and responsibility."

### Key Brand Messages

- Frontier of AI — builders, operators, founders, engineers, designers, creatives
- Clear minds, thinking clearly about technology and responsibility
- Calm contemplation at the edge of the unknown
- Curiosity only works with humility
- Walking carefully where the map grows thin
- An initiative by Jodok Batlogg

### Content Tone

- Calm and contemplative, not hype-driven
- Intellectually honest about uncertainty
- Forward-looking but grounded
- Emphasizing responsibility alongside innovation
- Welcoming to thoughtful practitioners
- Cartography and exploration metaphors welcome

## Assets

### Master Template

Das `MasterTemplate.pptx` ist die **einzige zulässige Vorlage** für alle PowerPoint-Präsentationen.

**Erstellung:**
```bash
# Template aus dem Skript generieren (einmalig)
python scripts/generate_master_template.py
# Generiert: assets/MasterTemplate.pptx
```

**Inhalt:**
- 20 vordefinierte Slide-Layouts mit HBD Dark Branding
- Theme mit Farbschema "Here Be Dragons" (Dark Layout)
- Cormorant Garamond (Überschriften) / Inter (Body)
- Dark-Hintergrund (#06121f) mit Gold-Akzenten
- 12 Beispielfolien (werden beim Laden entfernt)

### Example Presentations

Der `examples/`-Ordner enthält vollständige, funktionierende Beispiel-Scripts:

| Datei | Beschreibung |
|-------|-------------|
| `create_hbd_presentation.py` | Standard PPTX-Präsentation mit HBD Branding |
| `create_hbd_pdf_report.py` | PDF-Bericht mit HBD Branding (ReportLab) |

## Slide Layouts & Placeholder-Referenz

Das MasterTemplate.pptx enthält **20 Layouts** (Index 0–19).

### Layout-Übersicht

| Index | Layout Name | Placeholder (idx → Zweck) | Verwendung |
|-------|-------------|---------------------------|------------|
| **0** | **Deckblatt** | `0`=Titel, `1`=Untertitel | Titelfolie, Projektstart |
| **1** | **Agenda** | `0`=Titel, `1`=Inhalt | Überblick, Roadmap |
| **2** | **Kapiteltrenner** | `1`=Titel | Kapitelwechsel, Gold-Hintergrund |
| **3** | **Text 1-spaltig** | `0`=Titel, `1`=Inhalt | Standard-Inhaltsfolie |
| **4** | **Text 2-spaltig** | `0`=Titel, `1`=Sp1, `2`=Sp2 | Vergleich, Pros/Cons |
| **5** | **Zitat/Epigraph** | `0`=Zitat, `1`=Quelle | Inspirierende Zitate |
| **6** | **Text + Bild links** | `0`=Titel, `1`=Text, `2`=Bild | Bild links, Text rechts |
| **7** | **Text + Bild rechts** | `0`=Titel, `1`=Text, `2`=Bild | Text links, Bild rechts |
| **8** | **Bild vollflächig** | `0`=Titel, `1`=Bild | Vollbild-Diagramm, Foto |
| **9** | **Bild + Caption** | `0`=Titel, `1`=Bild, `2`=Caption | Bild mit Erläuterung |
| **10** | **3 Spalten** | `0`=Titel, `1`=Sp1, `2`=Sp2, `3`=Sp3 | Frameworks, Kategorien |
| **11** | **Timeline** | `0`=Titel, `1`=Timeline-Elements | Roadmap, Meilensteine |
| **12** | **Statement** | `0`=Titel | Große einzelne Aussage |
| **13** | **Diagramm** | `0`=Titel, `1`=Diagramm | Datenvisualisierung |
| **14** | **Code-Folie** | `0`=Titel, `1`=Code-Block | Technische Beispiele |
| **15** | **Zwei Bilder** | `0`=Titel, `1`=Bild1, `2`=Bild2 | Vorher/Nachher, Vergleich |
| **16** | **Liste** | `0`=Titel, `1`=Liste | Nummerierte Punkte |
| **17** | **Footer-Info** | `0`=Titel, `1`=Info | Impressum, Quellen |
| **18** | **Danke** | `0`=Titel, `1`=Untertitel | Abschlussfolie |
| **19** | **Nur Headline** | `0`=Titel | Minimalistische Folie |

## PDF-Generierung mit ReportLab — Pflicht-Workflow

### Voraussetzungen

```bash
pip install reportlab jinja2
```

### Standard-Script-Struktur

Jedes PDF-Report-Script MUSS diesem Muster folgen:

```python
#!/usr/bin/env python3
"""
Erstellt einen HBD-gestylten PDF-Bericht.
Verwendet ReportLab mit Here Be Dragons Brand-Guidelines.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle,
    PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from pathlib import Path

# ── HBD Brand-Farben ──
HBD_GOLD       = HexColor("#d7b46a")
HBD_INK        = HexColor("#06121f")
HBD_PARCHMENT  = HexColor("#f5f1e8")
HBD_TEXT       = HexColor("#45413c")
HBD_TEXT_LIGHT = HexColor("#e8e4dc")
HBD_CTA_LIGHT  = HexColor("#b5c5d2")

# ── HBD Typografie ──
def hbd_styles():
    """Return a dict of HBD-brand ParagraphStyles."""
    styles = getSampleStyleSheet()
    
    # Deckblatt-H1
    styles.add(ParagraphStyle(
        name='HBD-Deckblatt',
        fontName='Helvetica',  # Cormorant Garamond als .ttf laden wenn möglich
        fontSize=36,
        textColor=HBD_INK,
        leading=44,
        spaceAfter=12,
        alignment=TA_LEFT,
    ))
    
    # Kapitel-H2
    styles.add(ParagraphStyle(
        name='HBD-Kapitel',
        fontName='Helvetica',
        fontSize=28,
        textColor=HBD_GOLD,
        leading=34,
        spaceBefore=24,
        spaceAfter=12,
    ))
    
    # Abschnitt-H3
    styles.add(ParagraphStyle(
        name='HBD-Abschnitt',
        fontName='Helvetica',
        fontSize=20,
        textColor=HBD_INK,
        leading=24,
        spaceBefore=16,
        spaceAfter=8,
    ))
    
    # Body Text
    styles.add(ParagraphStyle(
        name='HBD-Body',
        fontName='Helvetica',
        fontSize=11,
        textColor=HBD_TEXT,
        leading=18,
        spaceAfter=8,
        alignment=TA_JUSTIFY,
    ))
    
    # Zitat
    styles.add(ParagraphStyle(
        name='HBD-Zitat',
        fontName='Helvetica',
        fontSize=14,
        textColor=HBD_GOLD,
        leading=22,
        leftIndent=20,
        spaceBefore=12,
        spaceAfter=12,
        fontStyle='italic',
    ))
    
    # Caption
    styles.add(ParagraphStyle(
        name='HBD-Caption',
        fontName='Helvetica',
        fontSize=9,
        textColor=HBD_CTA_LIGHT,
        leading=12,
        alignment=TA_CENTER,
    ))
    
    # Footer
    styles.add(ParagraphStyle(
        name='HBD-Footer',
        fontName='Helvetica',
        fontSize=8,
        textColor=HBD_CTA_LIGHT,
        leading=10,
        alignment=TA_CENTER,
    ))
    
    return styles

# ── Hauptfunktion ──

def create_pdf_report():
    """Erstellt den PDF-Bericht."""
    output_path = Path("HBD_Report.pdf")
    
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=20*mm,
        rightMargin=20*mm,
        topMargin=20*mm,
        bottomMargin=20*mm,
    )
    
    styles = hbd_styles()
    story = []
    
    # === DECKBLATT ===
    story.append(Spacer(1, 40*mm))
    story.append(Paragraph("Projektname", styles['HBD-Deckblatt']))
    story.append(Paragraph("Untertitel der Präsentation", styles['HBD-Kapitel']))
    story.append(Spacer(1, 10*mm))
    story.append(HRFlowable(width="30%", thickness=1, color=HBD_GOLD))
    story.append(Spacer(1, 20*mm))
    
    # === INHALTSVERZEICHNIS ===
    story.append(Paragraph("Inhaltsverzeichnis", styles['HBD-Kapitel']))
    story.append(Spacer(1, 8*mm))
    
    # === KAPITEL ===
    story.append(Paragraph("Kapitel 1: Einleitung", styles['HBD-Kapitel']))
    story.append(Paragraph("Einleitender Text...", styles['HBD-Body']))
    
    # === ABSCHLUSS ===
    story.append(PageBreak())
    story.append(Spacer(1, 30*mm))
    story.append(Paragraph("Vielen Dank.", styles['HBD-Deckblatt']))
    story.append(Paragraph("Fragen?", styles['HBD-Kapitel']))
    
    doc.build(story)
    print(f"✅ Erstellt: {output_path}")

if __name__ == "__main__":
    create_pdf_report()
```

### Wichtige Regeln für Script-Erstellung

1. **IMMER** HBD-Farben aus der Palette verwenden (niemals eigene Farben erfinden)
2. **IMMER** `HBD_PARCHMENT` als Seitenhintergrund bei Deckblättern verwenden
3. **IMMER** `HBD_GOLD` als Akzentfarbe für Trennlinien, Rahmen, Highlights
4. **IMMER** `HBD_INK` als Primärfarbe für Überschriften
5. **IMMER** `HBD_TEXT` als Primärfarbe für Fließtext
6. **IMMER** `HBD_PARCHMENT` als Seitenhintergrund für PDFs (nicht Weiß!)
7. Cormorant Garamond als .ttf laden falls verfügbar — sonst Helvetica als Fallback
8. Output-Pfad MUSS außerhalb des Skills-Verzeichnisses liegen
9. PDF-Dateien sollten nicht größer als 10MB werden (Bildoptimierung)

## Content Guidelines

### Layout-Prinzipien

- **Weniger ist mehr** — viel Whitespace, nicht überladen
- **Pergament-Hintergrund** (#f5f1e8) statt reines Weiß
- **Gold-Akzente** sparsam einsetzen — nur für wichtige Highlights
- **Cartography-Metaphern** willkommen — Karten, Grenzen, Kompass-Rose
- **Numerierung** — Kapitel mit "01", "02", etc. nummerieren

### Gold-Verwendung

| Verwendung | Gold-Tönung |
|---|---|
| Trennlinien, Unterstreichungen | `#d7b46a80` (50%) |
| Kapitel-Überschriften | `#d7b46a` (100%) |
| Hover-Effekte (Digital) | `#d7b46a99` (60%) |
| Dezente Rahmen | `#d7b46a40` (25%) |
| Hintergrund-Tönung | `#d7b46a1a` (10%) |

### Do's & Don'ts

| ✅ Do | ❌ Don't |
|---|---|
| Pergament-Hintergrund verwenden | Reines Weiß (#FFFFFF) als Hintergrund |
| Gold sparsam als Akzent | Gold als dominante Farbe |
| Cormorant Garamond für Überschriften | Sans-Serif für alle Elemente |
| Viel Whitespace lassen | Folien/Z Seiten voll schreiben |
| "Hic sunt dracones" als Zitat/Easter Egg | HBD-Logo ohne Genehmigung verwenden |

## The Here Be Dragons Initiative

- **Initiative by**: Jodok Batlogg
- **Website**: here-be-dragons.ai
- **Mission**: A calm space for humans I trust at the frontier of AI
- **Audience**: Builders, operators, founders, engineers, designers, creatives
- **Values**: Clear minds, responsibility, humility, curiosity

## Appendix

### Erstellungs-Vermerk

> **KI-Modell:** Qwen3.6-35B-A3B (GGUF, Q5_K_XL)
> **Harness:** nous hermes, v0.17.0
> **Erstellungsdatum:** 29.06.2026
