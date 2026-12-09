# ai-language-traces

An agent skill that checks German text for traces of machine generation and, for your own
texts, for good German prose. The result is a graded verdict (proven, clear traces, isolated traces, no traces found, cannot be assessed)
with the quoted passages it rests on and the other explanations that fit just as well.

The skill keeps three questions apart: did a machine do the wording, was the text translated
from another language, and does the author know the subject. Clumsy German more often points
to translation than to a machine, so each stumbling point is assigned its likely cause.

English texts work too. The script has an English pattern subset, and for English texts
meant for publication the skill looks for Germanisms.

## Requirements

Python 3.10 or newer, standard library only. [uv](https://docs.astral.sh/uv/) is optional;
the script carries inline metadata so `uv run --script` works without a virtual environment.
To check Markdown files, the skill renders them to HTML first with `uv run --with markdown`.

## Install

```sh
git clone https://github.com/here-be-dragons-ai/skills.git
ln -s "$PWD/skills/ai-language-traces" ~/.claude/skills/ai-language-traces
```

Any other agent harness works the same way: point it at the directory containing
`SKILL.md`. Paths inside `SKILL.md` assume `~/.claude/skills/ai-language-traces`.

## Quick start

```sh
S=~/.claude/skills/ai-language-traces/scripts/ai-language-traces.py
uv run --script $S https://example.org/de/            # full report with the page text
uv run --script $S page.html --no-text                # saved HTML, report only
uv run --script $S https://example.org/de/ https://example.org/en/   # comparison table
uv run --script $S https://example.org/de/ --archive  # adds an age check on archive.org
uv run --script $S page.html --json                   # every finding as JSON
```

The script only counts and quotes. It separates the reading text from
navigation and footer, then reports hard artefacts (chatbot phrases, placeholders, citation
markers, leftover Markdown), technology hints (site builders, generator tags, chatbot
`utm_source` links), contrast figures, punchlines, triads, stock phrases, punctuation and
sentence rhythm, traces of translation from English, and concrete details as a
counter-indication. The interpretation, against dated reference values, is the skill's job.

`--archive` sends the URL to archive.org. Leave it off for confidential checks.

## Layout

```
ai-language-traces/
├── SKILL.md                       # procedure, grades, evidence rules, result template
├── references/
│   ├── traits.md                  # trait catalogue by family, reference values, sources
│   └── style.md                   # style rules for your own German texts
└── scripts/ai-language-traces.py  # fetch, parse and count; standard library only
```

## Limits

- The reference values come from a small, dated sample (13 human pages from 2021, 8 machine
  texts from two models) on which the patterns were also tuned. They calibrate the script;
  they do not validate it.
- Traits go stale as models are trained away from known tells. The catalogue is dated and
  should be reviewed every six months.
- How much a human edited a machine draft cannot be read from the text.
- The skill deliberately avoids detector services: they send text to third parties and
  misjudge short, non-English and non-native texts too often.
