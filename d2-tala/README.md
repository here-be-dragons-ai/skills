# d2-tala

Diagrams as code with [D2](https://github.com/d2lang/d2) and its native layout
engine **TALA** — architecture, flow, sequence, ER, C4 and grid diagrams rendered
to SVG, PNG, PDF, PPTX, GIF or ASCII from a plain `.d2` source.

TALA is built for software architecture diagrams and is bundled in the `d2`
binary since **v0.9.0** — no `d2plugin-tala`, no license key, no watermark.
Older guides on the web still describe the retired plugin; the official installer
now rejects its `--tala` flag.

## Requirements

```sh
brew install d2                                    # macOS, 0.9.0 or newer
curl -fsSL https://d2lang.com/install.sh | sh -s -- # everything else
```

Verify with `d2 layout` — the list must contain `tala (bundled)`.

## Install

```sh
git clone https://github.com/here-be-dragons-ai/skills.git
ln -s "$PWD/skills/d2-tala" ~/.claude/skills/d2-tala
```

Any other agent harness works the same way: point it at the directory containing
`SKILL.md`. Paths inside `SKILL.md` assume `~/.claude/skills/d2-tala`.

## Quick start

```sh
./scripts/d2-render.sh --doctor                 # check the toolchain
cp assets/starter.d2 mydiagram.d2
./scripts/d2-render.sh mydiagram.d2             # -> mydiagram.svg + mydiagram.png
./scripts/d2-render.sh --seeds 7,11,23 mydiagram.d2   # different layout attempts
./scripts/d2-render.sh --watch mydiagram.d2     # live reload in the browser
```

The renderer validates before writing, emits SVG for delivery and PNG for visual
inspection, and reports the engine and seeds it used.

## Layout

```
d2-tala/
├── SKILL.md                  # workflow, TALA rules, troubleshooting
├── references/
│   ├── tala.md               # TALA-only features, seeds, engine limits, when to use elk/dagre
│   ├── authoring.md          # D2 language cheat sheet, verified against d2 0.9.0
│   └── cli.md                # every flag, env var, theme id, output format
├── scripts/d2-render.sh      # doctor + render wrapper
└── assets/starter.d2         # working architecture diagram to copy
```

## Why TALA

Only TALA supports `near: <object>`, `top`/`left` position locking, `width`/`height`
on containers, container-to-descendant connections and per-container `direction`.
`d2` refuses to compile those with dagre or elk, so the error message tells you to
switch back.

When a layout comes out badly, the fix order that works: **reseed first**
(`--seeds`, cheapest by far), then fix the model (containers, fewer redundant
edges), then `direction`, and only then hand-placed constraints.
