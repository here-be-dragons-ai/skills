# Traits catalogue

As of 2026-11-22. Traits go stale quickly. If this date is more than six months old, re-read
Q1 first and update the catalogue.

Weight of a trait:

| Mark | Meaning |
|---|---|
| ● | proof for the passage where it occurs |
| ◐ | counts when it accumulates with other families |
| ○ | carries nothing on its own; mention only as a side finding |
| ✕ | useless; do not use as an indication |

The letters A–F are the **families** the skill counts. Two hits from the same family are one
indication, not two. Examples are German, with English glosses, because the patterns target
German text.

## A Hard artefacts ●

Leftovers of a chatbot dialogue that nobody removed `[I: Q1]`.

| Trait | What it looks like | Caution |
|---|---|---|
| Chatbot talks about itself | „Als KI-Sprachmodell …" ("As an AI language model …"), „Stand meines Wissens" ("as of my knowledge") | common in 2022–2023, rare today |
| Reply opener and sign-off | „Gerne, hier ist die überarbeitete Fassung" ("Sure, here is the revised version"), „Ich hoffe, das hilft" ("I hope this helps") | texts *about* chatbots quote such lines |
| Placeholder | „[Ihr Firmenname]" ("[your company name]"), „[Datum einfügen]" ("[insert date]") | templates written by humans have them too |
| Citation markers | `contentReference[oaicite:1]`, `【12†source】` | – |
| Leftover Markdown | `**bold**`, `## Heading` in the visible text | also Markdown pasted wrongly by a human |
| Link tag | `utm_source=chatgpt.com` | proves the chatbot helped with research, not that it wrote the text `[I: Q1]` |

## B Rhetorical figures ◐

| Trait | What it looks like | Weight |
|---|---|---|
| Contrast and negation figures | „nicht X, sondern Y" ("not X but Y") · „X, kein Y." ("X, no Y.") · „Kein X, kein Y." · „Nicht nur X. Auch Y." · „X, statt zu Y" ("X instead of Y") · „ohne X, ohne Y" · „weniger X, mehr Y" ("less X, more Y") | ◐ the best-documented tell at present `[I: Q1]`; in our own measurement rare among humans in 2021 and, for machines, dependent on model and prompt `[B: Q7]` |
| Uniform devices | Every section is built the same way and fires the same figure: maxim as headline, two sentences, closing punchline | ◐ `[A]`; humans vary their devices, if only out of boredom |
| Triads | „schnell, sicher und einfach" ("fast, secure and simple") | ○ named by Q1, does not separate the groups in Q7 |
| Punchlines | „Das Ergebnis? Mehr Zeit." ("The result? More time.") · „Kurz gesagt: …" ("In short: …") | ○ old copywriting school |

## C Punctuation ◐

| Trait | Finding | Weight |
|---|---|---|
| Comma density | Machine texts attach afterthoughts with a comma („…, nur lesend, mit Quelle und Datum", "…, read-only, with source and date") where humans use a dash, a colon, an „und" or a new sentence. In Q7 the only measure that separates both groups completely. | ◐ `[B: Q7]`, small sample |
| Dashes | Until about autumn 2026 having *too many* dashes counted as a tell; since then newer models partly avoid them altogether, with more commas and periods as a result `[I: Q1]`. In Q7 one model uses none at all, the other uses some in every text; 4 of 13 human pages have none. | ○ neither many nor none carries weight on its own |
| Em dash without spaces ("word—word") | English typesetting in a German text | ○ points to an English source; says nothing about a machine |

## D Vocabulary ○

Goes stale fastest, because models are deliberately steered away from it.

- English favourite words (*delve, tapestry, pivotal, testament to, stands as*) are well
  documented for English texts `[B: Q1, Q5]`. One or two hits can be chance `[I: Q1]`.
- Marketing language („nahtlos" "seamless", „revolutionär", „auf das nächste Level" "to the
  next level") was typical in 2023–2025 and no longer is for newer models `[I: Q1]`. In Q7
  human writers in 2021 use as much of it as the weaker model and more than the stronger one
  `[B: Q7]`.
- For German there is no comparably maintained catalogue; a short search found none. German
  word lists from advice blogs are unverified `[A]`.

## E Stumbling points ◐

Found only by reading. This is what strikes readers as "clumsy", and each kind has more than
one possible cause. Examples are invented.

| Kind | What it looks like | Possible causes |
|---|---|---|
| **E1 Loan translation** | „Gebaut für Teams, die liefern." ("Built for teams that deliver.") · „Das macht den Unterschied." ("That makes the difference.") · „in 2024" | translation; a writer who thinks in English at work; a machine with an English source |
| **E2 Valency and reference** | Verb missing a required complement, wrong preposition, relative clause without an anchor: „Es knüpft an, was Sie kennen." | compression to headline length by a human or machine; translation |
| **E3 Over-compression** | Ellipsis that does not work in German: „Ein Klick, kein Projekt." ("One click, no project.") · „Eine für den Alltag, eine quer." | a "short and direct" prompt to a machine; copywriters |
| **E4 Skewed image** | A thing with a human quality: „die ehrliche Auswertung" ("the honest analysis"), „ein Werkzeug, das zuhört" ("a tool that listens") | machine; copywriters |
| **E5 Register break** | Switching between *du* and *Sie*, English leftovers on buttons, jargon without introduction | several hands; site-builder template; incomplete translation |
| **E6 Empty formula** | A sentence that fits any product; a maxim that sounds clever and commits to nothing | machine without subject knowledge; human without subject knowledge |

**Back-translation test** for E1: set the sentence word for word into English. If that gives
a common English sentence while the German one sounds off, it was carried over. The test
shows *that* something was translated, not *who* translated it.

**Compare language versions:** if both versions carry idioms of the other language
(anglicisms in the German, Germanisms in the English), that points to a bilingual writer or a
closely guided translation, and against a freely composing machine, which writes
idiomatically in each language on its own terms `[A]`.

## F Form ○

English title case in headings, bold lead-ins in list items, emoji before headings,
typographic quotation marks `[I: Q1]`. On designed web pages these are usually decided by
the template, not the writer. Headings written as a full sentence with a period are not a
tell: in Q7, human pages have up to 21 of 43.

## G What does not work ✕

- **Detector services.** The provider of the best-known chatbot withdrew its own classifier
  after six months: it caught 26 % of machine texts, wrongly flagged 9 % of human texts, was
  unusable below 1000 characters and was only recommended for English `[B: Q2]`. Detectors
  flag texts by non-native speakers as machine-written disproportionately often `[B: Q3]`.
- **Flawless grammar, formal tone, "sounds robotic", individual transition words** `[I: Q1]`.
- **Sentence length and uniformity.** In Q7 the groups overlap almost completely.
- **Marketing phrases**: see D.

## H What speaks for a human

- **Age.** Text that was there before 2022-11-30 was not written by a chatbot `[I: Q1]`. This
  is the only hard counter-indication.
- **Quirks machines rarely produce** `[A]`: typos, dialect, inconsistent spellings of the same
  word, rambling asides, references only insiders understand.
- **Unevenness** `[A]`: sections visibly by different hands and with different care.
- **Verifiable details** (figures with a date, names, places) point to first-hand substance.
  They say nothing about who built the sentences.

Readers who themselves use language models heavily detect English machine
texts very reliably: five of them, by majority vote, were wrong on 1 of 300 articles and
relied on vocabulary, tone and originality `[B: Q4]`. That the same holds for German web
pages and for a reading language model has not been shown `[A]`.

## Reference values

Our own measurement of 2026-11-22 with `scripts/ai-language-traces.py` `[B: Q7]`. Range, median
in parentheses.

| Measure | Humans 2021 (n = 13) | Model A (n = 4) | Model B (n = 4) |
|---|---|---|---|
| Contrast and negation figures per 1000 words | 0–3.3 (0); 8 pages with none | 0–11.4 (1.6) | 5.2–11.5 (6.5) |
| Commas per 100 words | 1.9–4.9 (3.6) | 5.7–8.3 (7.2) | 5.2–6.0 (5.5) |
| Dashes per 1000 words | 0–12.3 (1.9); 4 pages with none | 0 in all four | 2.9–7.8 (4.8) |
| Stock phrases and marketing words per 1000 words | 0–10.8 (0) | 0 | 0–9.2 (4.1) |
| Triads per 1000 words | 0–9.8 (6.5) | 0–12 (6.1) | 6.8–15.7 (11.9) |
| Punchlines per 1000 words | 0–12.6 (2.5) | 2.8–6.2 (3.0) | 0–5.7 (3.3) |
| Sentence ends per 100 words | 5.1–9.9 (6.0) | 6.2–8.0 (7.1) | 6.1–8.5 (7.4) |
| Words per sentence | 9.2–15.6 (11.6) | 11.6–14.7 (13.1) | 11.0–14.9 (12.7) |
| Variation of sentence length | 0.39–0.92 (0.55) | 0.39–0.49 (0.42) | 0.36–0.50 (0.38) |

**Rule of thumb** `[I: Q7]`: more than 5 contrast figures per 1000 words and more than 5
commas per 100 words are conspicuous. Below 400 words, also require at least three hits,
because a single one shifts the density there by about three points.

What the numbers do *not* support:

- **Small, self-selected sample.** 13 home pages of German-language software vendors as of
  June 2021; 8 texts from two models, two each with a neutral prompt and two with "short,
  direct, no marketing phrases".
- **The patterns were tuned on these texts.** The table is therefore not an independent test
  of the script but its calibration.
- **Unequal text types.** The human pages are real pages with tiles and short lines; the
  machine texts are continuous prose from a single prompt.
- **2021 is not 2026.** People write differently today too, and many have adopted the
  machines' tone. Pages from 2026 with certain human authorship are missing from the sample.
- **Edited machine texts are missing.** No measure shows how much a human reworked a text.

The 13 pages: personio.de, sipgate.de, sevdesk.de, fabasoft.com/de, shopware.com/de,
staffbase.com/de, placetel.de, d-velop.de, lexoffice.de/buchhaltungssoftware, easybill.de,
bitpanda.com/de, rubicon.eu, kufgem.at, each in the archived state closest to 2021-06-15.

To extend: measure confirmed cases (known origin) with
`scripts/ai-language-traces.py <page> <page> …` and add them here, with date, origin and
number of texts.

## Images and scaffolding

Only on request, and as a separate statement. The script reports generator meta tags,
site builders that generate whole pages from a single prompt, and image names with a
generator hint. Such a builder makes machine text more likely but does not prove it. Images
are judged by looking at the image: text inside the image, hands, repeating patterns,
impossible shadows. That is a craft of its own with its own error rate and does not belong in
the grade for the text.

## Sources

| No. | Source | What it supports |
|---|---|---|
| Q1 | Wikipedia, "Signs of AI writing" (WikiProject AI Cleanup), <https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing>, read 2026-11-22 | Field catalogue from the observations of many editors, continuously maintained; by its own account "observations, not rules". One source, in English, about encyclopaedia texts, hence at most an indication. |
| Q2 | OpenAI, "New AI classifier for indicating AI-written text" (2023; withdrawn as of 2023-07-20), <https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/> | Hit rates and limits of its own classifier |
| Q3 | Liang, Yuksekgonul, Mao, Wu, Zou: "GPT detectors are biased against non-native English writers" (2023), arXiv:2304.02819 | Misjudgements of non-native speakers |
| Q4 | Russell, Karpinska, Iyyer: "People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text" (ACL 2025), arXiv:2501.15654 | Accuracy of experienced readers, English articles |
| Q5 | Kobak, González-Márquez, Horvát, Lause: "Delving into LLM-assisted writing in biomedical publications through excess vocabulary", Science Advances 11 (27), 2025, arXiv:2406.07016 | Vocabulary shift since 2023, English scientific texts |
| Q6 | Reinhart et al.: "Do LLMs write like humans? Variation in grammatical and rhetorical styles", PNAS 122 (2025), e2422455122, arXiv:2410.16107 | Systematic style differences even in larger models; background only, not used for individual traits |
| Q7 | Own measurement, 2026-11-22: 13 pages as of June 2021 via web.archive.org; 8 machine texts of about 350 words each (model A: Claude Sonnet, model B: Qwen3.6-35B, local) | Reference values |

Q2 to Q6 were read through their abstracts, not in full.
