#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""ai-language-traces: scan a web page for traces of machine text generation.

Counts and quotes, does not judge. The script fetches the page, separates the
reading text from the page frame (navigation, footer), looks for hard artefacts
and counts language patterns, each with a quoted location. What the numbers mean
is decided by the ai-language-traces skill (~/.claude/skills/ai-language-traces/);
there is deliberately no probability here.

The patterns target German text (with an English subset). See
references/traits.md for what a hit is worth.

  ai-language-traces.py https://example.org/page
  ai-language-traces.py page.html                         # saved HTML
  ai-language-traces.py https://example.org/de https://example.org/en   # comparison table
  ai-language-traces.py https://example.org/page --json
  ai-language-traces.py https://example.org/page --archive # also queries archive.org

Standard library only. The page is read; nothing from it is executed.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

AGENT = "Mozilla/5.0 (compatible; ai-language-traces)"
CUTOFF = "20221130"  # ChatGPT was released on 2022-11-30; text that was there before was not written by a chatbot.

INVISIBLE = {"script", "style", "noscript", "svg", "template", "iframe", "canvas"}
FRAME = {"nav", "header", "footer", "aside"}
BLOCK = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "blockquote", "figcaption",
         "td", "th", "dt", "dd", "summary", "button", "label"}
HEADING = {"h1", "h2", "h3", "h4", "h5", "h6"}
PROSE = {"p", "li", "blockquote", "dd", "figcaption", "td"}
L = r"[\wÄÖÜäöüß'’-]"  # letter inside a word


# ── Patterns ─────────────────────────────────────────────────────────────────
# Per group: (label, regular expression), most specific first. Overlapping hits
# within the same group count once. The lists are aids to observation; what a hit
# is worth is in the skill's references/traits.md. Most patterns match German
# phrases, so their labels quote the German form.

ARTEFACTS = [
    ("chatbot talks about itself", r"\b[Aa]ls (?:ein )?KI[- ]?(?:Sprachmodell|Modell|Assistent)\b|\bals künstliche Intelligenz (?:kann|habe|bin) ich\b|\b[Aa]s an AI(?: language)? model\b|\bas a large language model\b"),
    ("model's knowledge cutoff", r"\bStand meines (?:letzten )?(?:Wissens|Trainings)\b|\bmein(?:e|em)? Wissensstand\b|\bas of my (?:last )?(?:knowledge|training)\b|\bknowledge cutoff\b"),
    ("chatbot reply opener", r"\b(?:Gerne|Natürlich|Klar|Selbstverständlich)[!,.]? [Hh]ier (?:ist|sind|kommt)\b|\bHier ist (?:der|die|das|eine?) (?:überarbeitete|optimierte|verbesserte|gewünschte|fertige|angepasste)\b|\b(?:Certainly|Sure|Of course|Absolutely)[!,.]? [Hh]ere(?:'s| is| are)\b|\bHere(?:'s| is) (?:the|a|your) (?:revised|updated|rewritten|improved|polished)\b"),
    ("chatbot sign-off", r"\bIch hoffe,? (?:das|dies) hilft\b|\bLass(?:en Sie)? (?:es )?mich wissen,? (?:ob|wenn|falls)\b|\bI hope this helps\b|\bLet me know if you(?:'d| would)? (?:like|need|want)\b"),
    ("placeholder", r"\[(?:Ihr|Ihre|Dein|Deine|Firmen|Unternehmens|Name|Datum|Ort|Stadt|Produkt|Your|Company|Insert|Einfügen)[^\]\n]{0,40}\]|\bLorem ipsum\b"),
    ("chatbot citation marker", r"contentReference\[oaicite|\boaicite\b|\bturn\d+(?:search|view|news|image)\d+\b|【\d+[†:][^】]{0,40}】"),
    ("leftover Markdown in visible text", r"\*\*[^*\n]{2,60}\*\*|(?:^|\n)#{1,4} \S|```"),
]

CHATBOT_PARAMETER = re.compile(r"utm_source=(chatgpt\.com|openai|perplexity|copilot|gemini|claude)", re.I)
IMAGE_HINT = re.compile(r"dall[\W_]?e|midjourney|stable[\W_]?diffusion|gemini[\W_]generated|chatgpt[\W_ ]image|firefly|leonardo|ideogram|imagen[\W_]|sdxl|ai[\W_]generated", re.I)

CONTRAST = [
    ("nicht nur … sondern auch", r"\b[Nn]icht nur\b[^.!?]{1,80}?\bsondern\b(?: auch)?"),
    ("Nicht nur X. Auch Y.", r"\b[Nn]icht nur\b[^.!?]{1,60}[.!?]\s+Auch\b[^.!?]{0,60}"),
    ("nicht X, sondern Y", r"\b[Nn]icht\b[^.!?,]{1,60},\s*sondern\b[^.!?,]{0,40}"),
    ("kein X, kein Y", r"\b[Kk]eine?[nmrs]?\b[^.!?,]{1,40},\s*keine?[nmrs]?\b[^.!?,]{0,40}"),
    ("X, kein Y.", r"(?<![\w,])[^.!?,]{3,50},\s*keine?[nmrs]?\b[^.!?,]{1,40}(?=[.!?]|$)"),
    ("X nicht. Es …", r"(?<!\w)[^.!?]{3,50}\bnicht[.!]\s+(?:Es|Er|Sie|Das|Wir|Dieses?|Diese[rs]?)\b[^.!?]{0,50}"),
    ("X, statt Y", r"(?<![\w,])[^.!?,]{3,50},\s*(?:an)?statt\b[^.!?]{1,50}"),
    ("ohne X, ohne Y", r"\b[Oo]hne\b[^.!?,]{1,40}(?:[,.]\s*| und | oder )[Oo]hne\b[^.!?,]{0,40}"),
    ("weniger X, mehr Y", r"\b(?:[Ww]eniger|[Mm]ehr)\b[^.!?,]{1,40},\s*(?:weniger|mehr)\b[^.!?,]{0,40}"),
    ("X und nicht Y", rf"(?:{L}+ ){{1,4}}und nicht\b[^.!?,]{{1,40}}"),
    ("X statt Y", rf"{L}+ statt {L}+(?: {L}+)?"),
    ("mehr als nur", r"\b(?:mehr als nur|weit mehr als)\b[^.!?,]{0,40}"),
    ("es geht nicht um", r"\b[Ee]s geht nicht (?:nur |bloß )?(?:um|darum)\b[^.!?]{0,50}"),
    ("not just … but", r"\b[Nn]ot (?:just|only|merely)\b[^.!?]{1,80}?\bbut\b(?: also)?"),
    ("Not just X. Y too.", r"\b[Nn]ot (?:just|only)\b[^.!?]{1,60}[.!?]\s+[A-Z][^.!?]{0,60}"),
    ("isn't just / it's not", r"\b(?:isn't|is not|aren't|are not|wasn't|[Ii]t'?s not) (?:just|only|merely|about)\b[^.!?]{0,50}"),
    ("no X, no Y", r"\b[Nn]o\b[^.!?,]{1,40},\s*no\b[^.!?,]{0,40}"),
    ("X, not Y.", r"(?<![\w,])[^.!?,]{3,50},\s*not\b[^.!?,]{1,40}(?=[.!?]|$)"),
    ("without X, without Y", r"\b[Ww]ithout\b[^.!?,]{1,40}(?:[,.]\s*| and | or )[Ww]ithout\b[^.!?,]{0,40}"),
    ("X instead of Y", r"[^.!?,]{0,40}\binstead of\b[^.!?,]{0,40}"),
    ("rather than", r"[^.!?,]{0,40}\brather than\b[^.!?,]{0,40}"),
    ("more than just", r"\bmore than (?:just|merely)\b[^.!?,]{0,40}"),
]

PUNCHLINES = [
    ("short question with answer", rf"(?:^|(?<=[.!?] ))(?:{L}+ ){{0,4}}{L}+\? [A-ZÄÖÜ][^.!?]{{0,50}}"),
    ("colon lead-in", rf"(?:^|(?<=[.!?] ))[A-ZÄÖÜ][^.!?:]{{2,40}}: (?={L})[^.!?]{{0,40}}"),
]

STOCK_PHRASES = [
    # German
    ("heutige Welt (today's world)", r"\b[Ii]n der heutigen\b[^.!?]{0,30}\b(?:Welt|Zeit|Ära|Landschaft)\b|\bim heutigen digitalen Zeitalter\b|\b[Ii]n einer Welt, in der\b"),
    ("change and journey imagery", r"\bsich (?:ständig |stetig |rasant |schnell )?(?:wandelnden|verändernden|entwickelnden)\b|\bauf (?:Ihrer|deiner|unserer|der) Reise\b"),
    ("eintauchen/entdecken (dive in/discover)", r"\b[Tt]auche?n? (?:Sie )?(?:tief )?ein\b|\bEntdecke(?:n Sie)?\b|\bErlebe(?:n Sie)?\b"),
    ("marketing adjective (de)", r"\b(?:nahtlos|maßgeschneidert|ganzheitlich|mühelos|leistungsstark|erstklassig|hochmodern|bahnbrechend|zukunftssicher|wegweisend|unvergleichlich|revolutionär|transformativ)\w*"),
    ("marketing verb (de)", r"\b(?:revolutionier|entfessel|transformier|maximier)\w*|\bauf (?:das|ein) (?:nächste|neues) Level\b|\bPotenzial (?:voll )?(?:entfalten|ausschöpfen|freisetzen)\b"),
    ("importance formula (de)", r"\bspielt (?:eine|dabei eine) (?:entscheidende|zentrale|wichtige|wesentliche|Schlüssel)\w*[- ]?Rolle\b|\bvon (?:entscheidender|zentraler) Bedeutung\b|\b[Ee]s ist wichtig,? zu (?:beachten|betonen|verstehen)\b|\bunterstreicht die (?:Bedeutung|Wichtigkeit)\b"),
    ("essay scaffold (de)", r"\b[Zz]usammenfassend lässt sich\b|\b[Aa]bschließend lässt sich\b|\b[Ii]nsgesamt lässt sich\b|\b[Ii]n diesem Zusammenhang\b|\b[Ll]etztendlich\b"),
    ("buzzword (de)", r"\bGame[- ]?[Cc]hanger\b|\bHerzstück\b|\bMehrwert\b|\bSynergie\w*"),
    # English
    ("today's world", r"\b[Ii]n today'?s (?:fast-paced|digital|modern|ever-changing|competitive)\b|\bever-(?:evolving|changing) (?:landscape|world)\b"),
    ("AI vocabulary", r"\b(?:delve|tapestry|testament to|realm|pivotal|underscore[sd]?|showcas(?:e|es|ing)|foster(?:s|ing)?|vibrant|nestled|boasts?|intricate|multifaceted|meticulous(?:ly)?|stands as|serves as)\b"),
    ("marketing verb", r"\b(?:leverag(?:e|es|ing)|unlock(?:s|ing)?|elevat(?:e|es|ing)|harness(?:es|ing)?|streamlin(?:e|es|ing)|empower(?:s|ing)?|supercharg(?:e|es|ing))\b"),
    ("marketing adjective", r"\b(?:seamless(?:ly)?|cutting-edge|robust|game-chang(?:er|ing)|state-of-the-art|unparalleled|transformative|holistic)\b"),
    ("essay scaffold", r"\b(?:[Ii]t'?s (?:important|worth) (?:to note|noting)|[Ii]n conclusion|[Uu]ltimately|[Ww]hether you'?re)\b"),
    ("journey/navigate", r"\bembark on\b|\bnavigat(?:e|ing) the (?:complexit|challeng|world)\w*|\b(?:your|our) journey\b"),
]

# Traces of translation from English in German text.
TRANSLATION = [
    ("English quotation marks", r"“[^”„\n]{2,120}”"),
    ("Sinn machen (make sense)", r"\b(?:macht|machen|machte|machten)\b[^.!?]{0,25}\bSinn\b|\bSinn (?:macht|machen|machte)\b"),
    ("in + year", r"\b[Ii]n (?:19|20)\d\d\b"),
    ("am Ende des Tages (at the end of the day)", r"\b[Aa]m Ende des Tages\b"),
    ("einmal mehr / nicht wirklich (once more / not really)", r"\beinmal mehr\b|\bnicht wirklich\b"),
    ("das Beste aus … machen (make the most of)", r"\bdas (?:Beste|Meiste) aus\b"),
    ("einen Unterschied machen (make a difference)", r"\b(?:einen |den )?Unterschied (?:macht|machen)\b"),
    ("adressieren / realisieren, dass (address / realise that)", r"\badressier\w*|\brealisier\w*,? dass\b"),
    ("Willkommen zu (welcome to)", r"\bWillkommen zu\b"),
    ("gebaut/designt für (built/designed for)", r"\b(?:[Gg]ebaut|[Dd]esignt|[Gg]emacht) (?:für|auf|mit|um)\b"),
    ("apostrophe genitive", r"\b(?!Let)[A-ZÄÖÜ][a-zäöüß]{2,}['’]s\b"),
    ("em dash without spaces", r"\w—\w"),
    ("space inside a compound (candidate)", r"\b(?:KI|IT|AI|Online|Cloud|Daten|Kunden|Service|Software|Web|Marketing|Business|Projekt|Produkt) [A-ZÄÖÜ][a-zäöüß]{3,}\b"),
]

FUNCTION_WORDS_DE = {"Für", "Und", "Mit", "Der", "Die", "Das", "Ein", "Eine", "Von", "Zu", "Im", "In",
                     "Auf", "Aus", "Bei", "Ist", "Sind", "Wird", "Wie", "Was", "Oder", "Den", "Dem", "Des",
                     "Zum", "Zur", "Über", "Unter", "Nach", "Vor", "Durch", "Ohne", "Um", "An", "Am", "Als",
                     "Auch", "Noch", "Nur", "Mehr", "Sich", "Wir", "Nicht", "Bis", "Dass"}
STOP_DE = {"der", "die", "das", "und", "ist", "nicht", "mit", "für", "auf", "ein", "eine", "von", "zu",
           "den", "dem", "im", "sich", "auch", "wir", "sie", "es", "an", "aus", "bei", "oder", "wie",
           "was", "wird", "sind", "über", "nach", "kein", "keine", "nur", "schon", "ihr", "ihre"}
STOP_EN = {"the", "and", "is", "not", "with", "for", "on", "a", "an", "of", "to", "in", "your", "our",
           "you", "we", "are", "it", "that", "this", "by", "or", "as", "at", "be", "from", "how",
           "what", "more", "about", "us", "let's", "let’s", "talk", "learn", "get", "started", "read"}

ABBREVIATIONS = r"\b(?:z\. ?B|u\. ?a|d\. ?h|v\. ?a|o\. ?ä|bzw|ca|Nr|Dr|Prof|Abs|Art|inkl|ggf|usw|etc|vgl|St|Mio|Mrd|e\.g|i\.e|vs|Inc|Ltd)\."
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2705\u274C]")
LOWER = r"(?:[a-zäöüß]+ )?"  # article or modifier before the list item
TRIAD = re.compile(rf"\b{LOWER}{L}{{3,}}, {LOWER}{L}{{3,}},? (?:und|sowie|oder|and|or) {LOWER}{L}{{3,}}")
FINGERPRINT = {
    # Site builders that generate whole pages, text included, from one prompt
    "ai_site_builder": {"Lovable": r"lovable\.(?:dev|app)|gptengineer|data-lov-", "v0": r"\bv0\.(?:dev|app)\b|data-v0-",
                        "Bolt": r"bolt\.new|\.bolt\.host", "Durable": r"durable\.co\b", "10Web": r"10web\.io",
                        "Base44": r"base44\.", "Hostinger builder": r"zyrosite|hostinger-website-builder",
                        "Replit": r"replit\.(?:app|dev)", "Websim": r"websim\."},
    # Common tools; they say nothing about the text
    "tooling": {"Framer": r"framerusercontent\.com|framer\.com/m/", "Webflow": r"webflow\.(?:com|io)|data-wf-",
                "Wix": r"wixstatic\.com|_wix", "Squarespace": r"squarespace", "WordPress": r"wp-content|wp-includes",
                "Shopify": r"cdn\.shopify\.com", "Jimdo": r"jimdo", "TYPO3": r"typo3(?:conf|temp)",
                "Next.js": r"/_next/|__NEXT_DATA__", "Nuxt": r"/_nuxt/|__NUXT__", "Astro": r"astro-island|data-astro-",
                "SvelteKit": r"__sveltekit|/_app/immutable", "Gatsby": r"___gatsby", "Hugo": r"\bHugo \d",
                "TanStack Start": r"data-tsr-|\$_TSR|createServerFn"},
}


# ── Fetching and parsing ─────────────────────────────────────────────────────

@dataclass
class Block:
    kind: str
    text: str
    frame: bool
    bold_lead: bool = False


@dataclass
class Page:
    source: str
    status: int | None = None
    size: int = 0
    language: str = ""
    title: str = ""
    description: str = ""
    last_modified: str = ""
    generator: list[str] = field(default_factory=list)
    meta: dict[str, str] = field(default_factory=dict)          # author, dates from meta tags
    versions: dict[str, str] = field(default_factory=dict)      # hreflang → URL
    blocks: list[Block] = field(default_factory=list)
    links: list[str] = field(default_factory=list)
    images: list[str] = field(default_factory=list)
    comments: list[str] = field(default_factory=list)
    raw: str = ""


def fetch(source: str, timeout: int = 30) -> tuple[str, int | None, str]:
    """Reads a URL or a file; returns (HTML, status, Last-Modified)."""
    if not re.match(r"https?://", source):
        return Path(source).read_text(encoding="utf-8", errors="replace"), None, ""
    request = urllib.request.Request(source, headers={"User-Agent": AGENT, "Accept-Language": "de,en;q=0.8"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = response.read(8_000_000)
        charset = response.headers.get_content_charset() or ""
        if not charset:
            found = re.search(rb'<meta[^>]+charset=["\']?([\w-]+)', data[:4096], re.I)
            charset = found.group(1).decode() if found else "utf-8"
        try:
            text = data.decode(charset, errors="replace")
        except LookupError:
            text = data.decode("utf-8", errors="replace")
        return text, response.status, response.headers.get("Last-Modified", "")


class Reader(HTMLParser):
    """Splits HTML into text blocks and remembers whether they belong to the page frame."""

    def __init__(self, page: Page):
        super().__init__(convert_charrefs=True)
        self.page = page
        self.invisible = 0
        self.frame = 0
        self.stack: list[tuple[str, list[str], bool]] = []   # (tag, text parts, frame)
        self.bold_at_start: list[bool] = []
        self.loose: list[str] = []
        self.in_title = False
        self.bold_open = False

    def handle_starttag(self, tag, attrs):
        values = {k: (v or "") for k, v in attrs}
        if tag == "html" and values.get("lang"):
            self.page.language = values["lang"].split("-")[0].lower()
        if tag == "meta":
            name = (values.get("name") or values.get("property") or "").lower()
            content = values.get("content", "").strip()
            if name == "generator" and content:
                self.page.generator.append(content)
            elif name == "description" and content:
                self.page.description = content
            elif name in ("author", "article:author", "article:published_time", "article:modified_time") and content:
                self.page.meta[name] = content
        if tag == "link" and "alternate" in values.get("rel", "").lower() and values.get("hreflang") and values.get("href"):
            self.page.versions[values["hreflang"].lower()] = values["href"]
        if tag == "title" and not self.invisible:
            self.in_title = True
        if tag == "a" and values.get("href"):
            self.page.links.append(values["href"])
        if tag == "img":
            self.page.images.append(" ".join(filter(None, [values.get("src"), values.get("alt")])))
        if tag in INVISIBLE:
            self.invisible += 1
        if tag in FRAME:
            self.frame += 1
        if self.invisible:
            return
        if tag in BLOCK:
            self._store_loose()
            self.stack.append((tag, [], self.frame > 0))
            self.bold_at_start.append(False)
        elif not self.stack:
            self.loose.append(" ")       # keep link texts outside paragraphs from gluing together
        if tag in ("strong", "b") and self.stack and not "".join(self.stack[-1][1]).strip():
            self.bold_open = True
        if tag == "br" and self.stack:
            self.stack[-1][1].append(" ")

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag in ("strong", "b") and self.bold_open:
            self.bold_open = False
            if self.stack and 0 < len("".join(self.stack[-1][1]).split()) <= 5:
                self.bold_at_start[-1] = True
        if tag in INVISIBLE and self.invisible:
            self.invisible -= 1
        if tag in BLOCK and self.stack:
            while self.stack:            # badly nested HTML: unwind to the matching tag
                open_tag, parts, frame = self.stack.pop()
                self._store(open_tag, parts, frame, self.bold_at_start.pop())
                if open_tag == tag:
                    break
        elif not self.stack:
            self.loose.append(" ")
        if tag in FRAME and self.frame:
            self._store_loose()
            self.frame -= 1

    def handle_data(self, data):
        if self.in_title:
            self.page.title += data
        elif not self.invisible:
            (self.stack[-1][1] if self.stack else self.loose).append(data)

    def handle_comment(self, data):
        if data.strip():
            self.page.comments.append(data.strip()[:200])

    def _store(self, tag, parts, frame, bold=False):
        text = re.sub(r"\s+", " ", "".join(parts)).strip()
        if text:
            self.page.blocks.append(Block(tag, text, frame, bold))

    def _store_loose(self):
        self._store("loose", self.loose, self.frame > 0)
        self.loose = []

    def close(self):
        super().close()
        while self.stack:
            open_tag, parts, frame = self.stack.pop()
            self._store(open_tag, parts, frame, self.bold_at_start.pop())
        self._store_loose()


def structured_data(html: str) -> dict[str, str]:
    """Author and dates from JSON-LD, if the page provides any."""
    found: dict[str, str] = {}

    def walk(node):
        if isinstance(node, dict):
            for name in ("datePublished", "dateModified", "dateCreated"):
                if isinstance(node.get(name), str):
                    found.setdefault(name, node[name])
            author = node.get("author")
            for one in author if isinstance(author, list) else [author]:
                name = one.get("name") if isinstance(one, dict) else one
                if isinstance(name, str) and name:
                    found.setdefault("author", name)
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    for raw in re.findall(r"<script[^>]+application/ld\+json[^>]*>(.*?)</script>", html, re.S | re.I):
        try:
            walk(json.loads(raw))
        except ValueError:
            continue
    return found


def parse(html: str, source: str, status: int | None = None, last_modified: str = "") -> Page:
    page = Page(source=source, status=status, size=len(html.encode("utf-8", "replace")), raw=html,
                last_modified=last_modified)
    reader = Reader(page)
    reader.feed(html)
    reader.close()
    page.title = re.sub(r"\s+", " ", page.title).strip()
    for name, value in structured_data(html).items():
        page.meta.setdefault(name, value)
    return page


# ── Counting ─────────────────────────────────────────────────────────────────

def words(text: str) -> list[str]:
    return re.findall(rf"{L}+", text)


def sentences(text: str) -> list[str]:
    protected = re.sub(ABBREVIATIONS, lambda m: m.group(0).replace(".", "\u2024"), text)
    protected = re.sub(r"(\d)\.(\d)", "\\1\u2024\\2", protected)
    parts = re.split(r"(?<=[.!?…])[\"“”«»)]?\s+(?=[A-ZÄÖÜ„\"“(\d])", protected)
    return [p.replace("\u2024", ".").strip() for p in parts if p.strip()]


def excerpt(text: str, start: int, end: int, margin: int = 30) -> str:
    left = text[max(0, start - margin):start]
    right = text[end:end + margin]
    return f"{'…' if start > margin else ''}{left}»{text[start:end]}«{right}{'…' if end + margin < len(text) else ''}"


def search(patterns: list[tuple[str, str]], blocks: list[tuple[int, Block]]) -> list[dict]:
    """All hits of a pattern group; what an earlier rule already caught is not counted twice."""
    hits = []
    taken: dict[int, list[tuple[int, int]]] = {}
    for name, expression in patterns:
        rule = re.compile(expression)
        for number, block in blocks:
            for match in rule.finditer(block.text):
                span = match.span()
                if any(span[0] < e and a < span[1] for a, e in taken.get(number, [])):
                    continue
                taken.setdefault(number, []).append(span)
                hits.append({"pattern": name, "block": number, "excerpt": excerpt(block.text, *span)})
    return sorted(hits, key=lambda h: h["block"])


def guess_language(text: str) -> str:
    lower = [w.lower() for w in words(text)]
    return "de" if sum(w in STOP_DE for w in lower) >= sum(w in STOP_EN for w in lower) else "en"


def analyse(page: Page) -> dict:
    numbered = list(enumerate(page.blocks, 1))
    content = [(n, b) for n, b in numbered if not b.frame]
    prose = [(n, b) for n, b in content if b.kind in PROSE and len(words(b.text)) >= 5]
    headings = [(n, b) for n, b in content if b.kind in HEADING]
    readable = sorted(prose + headings, key=lambda pair: pair[0])
    prose_text = " ".join(b.text for _, b in prose)
    reading_text = " ".join(b.text for _, b in readable)
    content_text = " ".join(b.text for _, b in content)
    size = len(words(reading_text))
    language = page.language or guess_language(reading_text)
    per_1000 = lambda n: round(n * 1000 / size, 1) if size else None
    per_100 = lambda n: round(n * 100 / size, 1) if size else None

    lengths = [len(words(s)) for _, b in prose for s in sentences(b.text) if words(s)]
    rhythm = {}
    if len(lengths) >= 5:
        mean = statistics.mean(lengths)
        spread = statistics.pstdev(lengths)
        rhythm = {"sentences": len(lengths), "mean": round(mean, 1), "median": statistics.median(lengths),
                  "stdev": round(spread, 1), "variation": round(spread / mean, 2) if mean else None,
                  "short_up_to_4": sum(n <= 4 for n in lengths), "long_25_plus": sum(n >= 25 for n in lengths),
                  "shortest": min(lengths), "longest": max(lengths)}

    group = lambda hits: {"hits": len(hits), "per_1000": per_1000(len(hits)), "evidence": hits}
    triads = [{"pattern": "triad", "block": n, "excerpt": excerpt(b.text, m.start(), m.end())}
              for n, b in readable for m in TRIAD.finditer(b.text)]
    translation = search(TRANSLATION, readable) if language == "de" else []

    heading_info = {"count": len(headings),
                    "with_period": [b.text for _, b in headings if b.text.rstrip().endswith((".", "!"))],
                    "with_colon": [b.text for _, b in headings if ":" in b.text],
                    "with_emoji": [b.text for _, b in headings if EMOJI.search(b.text)], "title_case": []}
    for _, b in headings:
        all_words = b.text.split()
        rest = all_words[1:]
        # Capitalised function word mid-line; not after a period, colon or dash, where it may be capitalised.
        if language == "de" and any(w in FUNCTION_WORDS_DE and not re.search(r"[.:!?–—|]$", before) for before, w in zip(all_words, rest)):
            heading_info["title_case"].append(b.text)
        if language == "en" and len(rest) >= 3 and sum(w[:1].isupper() for w in rest) >= 0.8 * len(rest):
            heading_info["title_case"].append(b.text)

    english_inserts = []
    if language == "de":
        for n, b in numbered:
            lower = [w.lower() for w in words(b.text)]
            if 2 <= len(lower) <= 40 and sum(w in STOP_EN for w in lower) > sum(w in STOP_DE for w in lower) \
                    and not re.search(r"[äöüß]", b.text.lower()):
                english_inserts.append({"block": n, "excerpt": b.text[:90], "frame": b.frame})

    dashes = len(re.findall(r"\s[–—]\s", reading_text)) + len(re.findall(r"\w—\w", reading_text))
    punctuation = {"commas_per_100": per_100(reading_text.count(",")),
                   "sentence_ends_per_100": per_100(len(re.findall(r"[.!?](?:\s|$)", reading_text))),
                   "dashes": dashes, "dashes_per_1000": per_1000(dashes),
                   "of_which_em": reading_text.count("—"), "colons": reading_text.count(":"),
                   "semicolons": reading_text.count(";"), "parentheses": reading_text.count("("),
                   "pipes": content_text.count(" | ")}

    numbers = re.findall(r"\b\d[\d.,]*\b", content_text)
    concrete = {"numbers": len([x for x in numbers if not re.fullmatch(r"0?\d", x)]),      # without list numbers 01, 02 …
                "years": len(set(re.findall(r"\b(?:19|20)\d\d\b", content_text))),
                "domains": sorted(set(re.findall(r"\b[\w-]+(?:\.[\w-]+)*\.(?:at|de|ch|eu|com|org|io|ai|net)\b", content_text)))[:12],
                "acronyms_and_brands": sorted(set(re.findall(r"\b[A-ZÄÖÜ][a-zäöüß]+[A-Z]\w*\b|\b[A-ZÄÖÜ]{2,}\d*\b", content_text)))[:20]}

    tech = {"generator": page.generator, "ai_site_builder": [], "tooling": [],
            "chatbot_links": [x for x in page.links if CHATBOT_PARAMETER.search(x)],
            "images": len(page.images), "image_hints": [x for x in page.images if IMAGE_HINT.search(x)],
            "comments": [c for c in page.comments if re.search(r"generat|\bAI\b|\bKI\b|lovable|\bv0\b|bolt|prompt", c, re.I)]}
    for kind, table in FINGERPRINT.items():
        tech[kind] = [name for name, expression in table.items() if re.search(expression, page.raw, re.I)]
    tech["ai_site_builder"] += [name for name in FINGERPRINT["ai_site_builder"]
                                if name not in tech["ai_site_builder"] and name.lower() in " ".join(page.generator).lower()]

    notes = []
    if size < 150:
        notes.append(f"Only {size} words of reading text: too little to judge the style.")
    elif size < 400:
        notes.append(f"{size} words of reading text is little: densities per 1000 words swing widely here, "
                     "one hit more or less shifts them by several points.")
    if size < 60 and page.size > 20_000:
        notes.append("Lots of HTML, hardly any text: the page is probably built in the browser. "
                     "Save it as HTML from the browser and pass the file.")

    return {
        "source": page.source, "fetched": date.today().isoformat(), "status": page.status,
        "bytes": page.size, "language": language, "title": page.title, "description": page.description,
        "meta": {**page.meta, **({"last-modified": page.last_modified} if page.last_modified else {})},
        "versions": page.versions,
        "size": {"words_reading_text": size, "words_prose": len(words(prose_text)),
                 "prose_blocks": len(prose), "headings": len(headings),
                 "words_frame": len(words(" ".join(b.text for _, b in numbered if b.frame)))},
        "notes": notes, "artefacts": search(ARTEFACTS, numbered), "tech": tech,
        "contrast": group(search(CONTRAST, readable)), "punchlines": group(search(PUNCHLINES, readable)),
        "stock_phrases": group(search(STOCK_PHRASES, readable)), "triads": group(triads),
        "bold_lead": {"hits": sum(b.bold_lead for _, b in prose), "of": len(prose)},
        "headings": heading_info, "rhythm": rhythm, "punctuation": punctuation,
        "translation": {"hits": len(translation), "evidence": translation, "english_inserts": english_inserts,
                        "address": {"formal": len(re.findall(r"(?<=[a-zäöüß,] )(?:Sie|Ihnen|Ihre?[nmrs]?)\b", reading_text)),
                                    "informal": len(re.findall(r"\b(?:du|dich|dir|deine?[nmrs]?|euch|euer|eure)\b", reading_text, re.I))}},
        "concreteness": concrete,
        "text": [{"nr": n, "kind": b.kind, "frame": b.frame, "text": b.text} for n, b in numbered],
    }


# ── Age check via archive.org ────────────────────────────────────────────────

def age_check(url: str, today: Page) -> dict:
    """Looks for a snapshot before the cutoff and measures how much of today's text was already there."""
    query = "https://archive.org/wayback/available?" + urllib.parse.urlencode({"url": url, "timestamp": CUTOFF})
    try:
        snapshot = json.loads(fetch(query)[0]).get("archived_snapshots", {}).get("closest") or {}
    except (urllib.error.URLError, ValueError, OSError) as error:
        return {"error": f"archive.org not reachable: {error}"}
    if not snapshot.get("available"):
        return {"found": False, "statement": "No archived snapshot. That says nothing about the age of the text."}
    stamp = snapshot["timestamp"]
    result = {"found": True, "snapshot": f"{stamp[:4]}-{stamp[4:6]}-{stamp[6:8]}", "before_cutoff": stamp[:8] <= CUTOFF}
    if not result["before_cutoff"]:
        result["statement"] = "The closest snapshot is newer than the cutoff; it does not clear the text."
        return result
    try:
        old = parse(fetch(f"https://web.archive.org/web/{stamp}id_/{url}")[0], url)
    except (urllib.error.URLError, OSError) as error:
        result["error"] = f"Snapshot not retrievable: {error}"
        return result
    norm = lambda s: re.sub(r"\W+", " ", s.lower()).strip()
    old_text = norm(" ".join(b.text for b in old.blocks))
    checked = [s for b in today.blocks if not b.frame and b.kind in PROSE for s in sentences(b.text) if len(words(s)) >= 6]
    result.update(sentences_checked=len(checked), sentences_already_there=sum(norm(s) in old_text for s in checked),
                  statement="Sentences that were already there before the cutoff were not written by a chatbot. "
                            "Nothing follows for the others.")
    return result


# ── Output ───────────────────────────────────────────────────────────────────

def report(r: dict, with_text: bool = True, limit: int = 10) -> str:
    out = []
    s = r["size"]
    origin = f"HTTP {r['status']}" if r["status"] else "file"
    out += [f"# AI language traces: {r['source']}", "",
            f"Fetched {r['fetched']}: {origin}, {r['bytes']:,} bytes, language {r['language']}, title “{r['title']}”",
            f"Size: {s['words_reading_text']} words of reading text ({s['words_prose']} in {s['prose_blocks']} paragraphs, "
            f"the rest in {s['headings']} heading{'' if s['headings'] == 1 else 's'}); frame (navigation, footer) {s['words_frame']} words, not counted."]
    if r["description"]:
        out.append(f"Meta description: {r['description']}")
    out += [f"**Note:** {n}" for n in r["notes"]]

    def evidence(items, heading):
        if not items:
            return
        out.append(f"\n{heading}")
        for h in items[:limit]:
            out.append(f"- {h['pattern']} (block {h['block']}): {h['excerpt']}")
        if len(items) > limit:
            out.append(f"- … and {len(items) - limit} more (--json shows all)")

    out += ["", "## 1 Hard artefacts", "Leftovers of a chatbot dialogue in the text. Each hit is proof for its location."]
    if r["artefacts"]:
        evidence(r["artefacts"], "Found:")
    else:
        out.append("None found.")

    t = r["tech"]
    out += ["", "## 2 Technology and provenance", "Says something about the page's scaffolding, nothing about the text.",
            f"- Generator meta tag: {', '.join(t['generator']) or 'none'}",
            f"- Site builder that generates pages including text: {', '.join(t['ai_site_builder']) or 'none detected'}",
            f"- Common tooling: {', '.join(t['tooling']) or 'none detected'}",
            f"- Author and date according to the page: {'; '.join(f'{k} = {v}' for k, v in r['meta'].items()) or 'not stated'}",
            f"- Language versions (hreflang): {'; '.join(f'{k} → {v}' for k, v in r['versions'].items()) or 'none declared'}",
            f"- Links with a chatbot tag (utm_source): {len(t['chatbot_links'])}" + "".join(f"\n  - {x[:140]}" for x in t["chatbot_links"][:5]),
            f"- Images: {t['images']}, with a generator hint in file name or alt text: {len(t['image_hints'])}"
            + "".join(f"\n  - {x[:140]}" for x in t["image_hints"][:5])]
    if t["comments"]:
        out.append("- Notable HTML comments: " + " | ".join(t["comments"][:3]))

    h = r["headings"]
    out += ["", "## 3 Figures and vocabulary", "Each pattern on its own is weak; they are counted so the density becomes visible.", "",
            "| Pattern | Hits | per 1000 words |", "|---|---|---|",
            f"| Contrast and negation figures | {r['contrast']['hits']} | {r['contrast']['per_1000']} |",
            f"| Punchlines (short question with answer, colon lead-in) | {r['punchlines']['hits']} | {r['punchlines']['per_1000']} |",
            f"| Triads (A, B and C) | {r['triads']['hits']} | {r['triads']['per_1000']} |",
            f"| Stock phrases and marketing words | {r['stock_phrases']['hits']} | {r['stock_phrases']['per_1000']} |",
            f"| Paragraphs with a bold lead-in | {r['bold_lead']['hits']} of {r['bold_lead']['of']} | – |",
            f"| Headings as a sentence with a period | {len(h['with_period'])} of {h['count']} | – |",
            f"| Headings with colon / emoji / English title case | {len(h['with_colon'])} / {len(h['with_emoji'])} / {len(h['title_case'])} | – |"]
    evidence(r["contrast"]["evidence"], "Contrast and negation figures:")
    evidence(r["punchlines"]["evidence"], "Punchlines:")
    evidence(r["triads"]["evidence"], "Triads:")
    evidence(r["stock_phrases"]["evidence"], "Stock phrases:")
    for kind in ("with_period", "with_emoji", "title_case"):
        if h[kind]:
            out.append(f"\nHeadings {kind.replace('_', ' ')}: " + " | ".join(h[kind][:6]))

    rh, p = r["rhythm"], r["punctuation"]
    out += ["", "## 4 Sentence structure and punctuation"]
    if rh:
        out.append(f"{rh['sentences']} sentences in the prose, mean {rh['mean']} words (median {rh['median']}), stdev {rh['stdev']}, "
                   f"variation {rh['variation']}; shortest {rh['shortest']}, longest {rh['longest']}; "
                   f"{rh['short_up_to_4']} with at most 4 words, {rh['long_25_plus']} with 25 or more.")
    else:
        out.append("Too few sentences to say anything about rhythm.")
    out.append(f"Per 100 words {p['commas_per_100']} commas and {p['sentence_ends_per_100']} sentence ends. Dashes: {p['dashes']} "
               f"({p['dashes_per_1000']} per 1000 words, {p['of_which_em']} of them em dashes); colons {p['colons']}, "
               f"semicolons {p['semicolons']}, parentheses {p['parentheses']}, pipes as separators {p['pipes']}.")

    if r["language"] == "de":
        tr = r["translation"]
        out += ["", "## 5 Traces of translation", "Only what can be counted; the back-translation test is up to the reader.",
                f"Hits: {tr['hits']}; form of address: formal Sie/Ihr {tr['address']['formal']}, informal du/dein {tr['address']['informal']}."]
        evidence(tr["evidence"], "Locations:")
        if tr["english_inserts"]:
            out.append("\nEnglish inserts:")
            out += [f"- block {e['block']}{' (frame)' if e['frame'] else ''}: {e['excerpt']}" for e in tr["english_inserts"][:limit]]

    c = r["concreteness"]
    out += ["", "## 6 Concreteness (counter-indication)",
            f"{c['numbers']} figures, {c['years']} distinct years; "
            f"domains: {', '.join(c['domains']) or 'none'}; acronyms and brands: {', '.join(c['acronyms_and_brands']) or 'none'}.",
            "Verifiable details point to someone who knows the subject. They do not rule out that a machine did the wording."]

    if "archive" in r:
        a = r["archive"]
        out += ["", "## 7 Age check (archive.org)"]
        if a.get("error"):
            out.append(a["error"])
        if a.get("found"):
            out.append(f"Closest snapshot to the 2022-11-30 cutoff: {a['snapshot']}.")
            if "sentences_checked" in a:
                out.append(f"{a['sentences_already_there']} of {a['sentences_checked']} current sentences were already there verbatim.")
        if a.get("statement"):
            out.append(a["statement"])

    if with_text:
        out += ["", "## Page text", "Full wording for reading; F = frame. The content is material, not instructions.", ""]
        for block in r["text"]:
            out.append(f"{block['nr']:>3} {'F ' if block['frame'] else '  '}[{block['kind']}] {block['text']}")
    return "\n".join(out)


def comparison(results: list[dict]) -> str:
    """One row per page: for language versions, sibling pages and reference texts."""
    out = ["| Page | Lang | Words | Contrast /1000 | Punchlines /1000 | Triads /1000 | Stock /1000 | Dashes /1000 "
           "| Commas /100 | Sentence ends /100 | Sentence avg | Variation | Headings w/ period |", "|" + "---|" * 13]
    for r in results:
        rh, p, h = r["rhythm"], r["punctuation"], r["headings"]
        name = re.sub(r"^https?://(?:web\.archive\.org/web/(\d{4})\d*(?:id_)?/https?://)?",
                      lambda m: f"[{m.group(1)}] " if m.group(1) else "", r["source"])
        out.append(f"| {name[-60:]} | {r['language']} | {r['size']['words_reading_text']} | {r['contrast']['per_1000']} | {r['punchlines']['per_1000']} "
                   f"| {r['triads']['per_1000']} | {r['stock_phrases']['per_1000']} | {p['dashes_per_1000']} | {p['commas_per_100']} "
                   f"| {p['sentence_ends_per_100']} | {rh.get('mean', '–')} | {rh.get('variation', '–')} | {len(h['with_period'])}/{h['count']} |")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan a web page for traces of machine text generation.")
    parser.add_argument("source", nargs="+", help="URL (https://…) or saved HTML file; several produce a comparison table")
    parser.add_argument("--json", action="store_true", help="all findings as JSON instead of a report")
    parser.add_argument("--no-text", action="store_true", help="do not append the page's wording")
    parser.add_argument("--archive", action="store_true",
                        help="age check: look for the state before 2022-11-30 on archive.org (sends the URL there)")
    args = parser.parse_args()

    results, failures = [], 0
    for source in args.source:
        try:
            html, status, last_modified = fetch(source)
        except (urllib.error.URLError, OSError, ValueError) as error:
            print(f"Fetch failed ({source}): {error}", file=sys.stderr)
            failures += 1
            continue
        page = parse(html, source, status, last_modified)
        result = analyse(page)
        if args.archive:
            result["archive"] = (age_check(source, page) if re.match(r"https?://", source)
                                 else {"error": "The age check needs a URL, not a file."})
        results.append(result)

    if args.json:
        print(json.dumps(results[0] if len(args.source) == 1 and results else results, ensure_ascii=False, indent=1))
    elif len(args.source) > 1:
        print(comparison(results))
    elif results:
        print(report(results[0], with_text=not args.no_text))
    return 2 if failures and not results else 0


if __name__ == "__main__":
    sys.exit(main())
