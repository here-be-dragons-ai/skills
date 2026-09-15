---
name: d2-tala
description: Author and render diagrams as D2 source with the TALA layout engine (`d2 --layout=tala`) to SVG, PNG, PDF, PPTX, GIF or ASCII. Use when asked to draw, render, or update an architecture, flow, sequence, ER/SQL, class, grid or C4-style diagram as code; when a `.d2` file needs writing, validating, formatting or re-rendering; or when converting a Mermaid/draw.io/whiteboard sketch into D2. Keywords: d2, d2lang, .d2, TALA, tala layout, diagram as code, render diagram.
---

# D2 diagrams with TALA

TALA is D2's native layout and edge-routing engine, built for software architecture
diagrams. Since **d2 v0.9.0 it ships bundled inside the `d2` binary** — no
`d2plugin-tala`, no license key, no watermark. Select it with `--layout=tala`,
`D2_LAYOUT=tala`, or `vars.d2-config.layout-engine: tala`.

Prefer TALA over dagre/elk for anything that looks like a system: services,
boundaries, data stores, nested containers. See `references/tala.md` for the cases
where dagre or elk is the better call.

All paths below are relative to this skill's directory,
`~/.claude/skills/d2-tala/` — use the absolute path when running the script from a
project directory.

## Preflight

Run once per session, before the first render:

```bash
~/.claude/skills/d2-tala/scripts/d2-render.sh --doctor
```

It verifies `d2` is on PATH, is `>= 0.9.0` (bundled TALA), and lists `tala`. If it
fails, install with `brew install d2` (macOS) or
`curl -fsSL https://d2lang.com/install.sh | sh -s --`, then re-run. Never install the
legacy TALA plugin — the installer rejects `--tala` and it is not needed.

## Workflow

1. **Write the `.d2` source.** It is the artifact that gets committed; rendered
   files are build output. Start from `assets/starter.d2`, or from
   `references/authoring.md` for syntax. Pin the engine in the source so a plain
   `d2 file.d2` and any editor preview reproduce the same picture:

   ```d2
   vars: {
     d2-config: {
       layout-engine: tala
     }
   }
   ```

2. **Render.** The script validates first, then writes SVG (for delivery) and PNG
   (for inspection):

   ```bash
   scripts/d2-render.sh path/to/diagram.d2
   ```

3. **Look at the PNG with the Read tool.** This is not optional — layout quality is
   the whole point of TALA and it cannot be judged from source or from an exit code.
   Check: overlapping shapes, edges crossing through containers, labels colliding
   with lines, an aspect ratio too extreme to be readable, orphaned nodes.

4. **Iterate** using the ladder below until the picture reads well.

5. **Report** the source path and the rendered paths, and state which engine and
   seeds produced the committed output.

## Fixing a bad layout — in this order

1. **Try other seeds.** TALA runs several deterministic attempts and keeps the best
   complete one. Different seeds give genuinely different arrangements, and this is
   the cheapest lever by far:
   `scripts/d2-render.sh --seeds 7,11,23 diagram.d2`
   When a seed set wins, freeze it in the source under
   `vars.d2-config.data.tala-seeds: [7; 11; 23]` (semicolons, not commas).
   A pinned set **silently wins over `--seeds`**, so once you have frozen one, a
   sweep against that file changes nothing — strip the pin from a scratch copy
   while exploring, then write the winner back.
2. **Fix the model, not the picture.** Group nodes that belong together into
   containers; a flat 40-node graph has no good layout. Remove edges that repeat
   what nesting already says.
3. **Set direction**, globally *and per container* (`direction` inside a container
   is TALA-only). This is the strongest structural lever after nesting: flipping one
   sub-container from `down` to `right` cut a real diagram from 3330 px to 1220 px
   tall. A container full of peers — config files, sibling services — almost always
   wants the opposite direction of its parent.
4. **Use TALA's constraints** — `near: <other object>` for small legends and notes,
   `width`/`height` on containers, `top`/`left` to lock a node. Reach for these last;
   each one is a hand-placed element that later edits have to maintain. Note that
   `near` runs after the main layout, so a *large* near-anchored node tends to land
   far from its anchor — connect big annotations with an edge instead
   (`references/tala.md`).

Do not hand-edit the SVG. Do not switch engines to dodge a layout problem before
step 1–3 have been tried.

## Conventions

- Keep `diagram.d2` and its outputs side by side; regenerate rather than patch.
- Themes: `--theme 0` (neutral, default) for docs, `--theme 3` for a bit of color,
  `--theme 300/301` for terminal looks, `--theme 303` for C4. Pair with
  `--dark-theme 200` when the target renders in both modes. Full list:
  `references/cli.md`.
- `--sketch` for a hand-drawn look in early-stage / brainstorming diagrams only.
- SVG for docs and the web, PNG for review and chat, PPTX/PDF for hand-off,
  `txt` (ASCII) when the diagram must live inside a terminal or a code comment.
- Multi-board sources (`layers`, `scenarios`, `steps`) expand into a *directory*
  named after the output file, not a single file.
- Icons via URL need network access at render time; a blocked network yields a
  diagram with missing icons and no hard error.

## Troubleshooting

| Symptom | Cause / fix |
| --- | --- |
| `layout engine "dagre" only supports constant values for "near"` (or similar for `top`/`left`, container `width`, container→descendant edges) | Those keywords are TALA-only. Render with `--layout=tala` and pin `layout-engine: tala` in the source. |
| `d2 layout` does not list `tala` | d2 older than 0.9.0. `brew upgrade d2`. |
| `invalid tala seed at index 0 (1, 5, 9)` | Comma-separated array in D2 source. Use `[1; 5; 9]` — D2 separates list items with `;` or newlines. Commas are only for the CLI flag. |
| `D2 object count exceeds limit 10000` / very slow render | Beyond TALA's engine limits (10k nodes, 50k edges, depth 256). Split the diagram or use layers. Raise `--timeout` for large but legal graphs. |
| Output file missing after a "success" message | Multi-board source — look for the directory `<output>/index.svg`. |
| Diagram is one huge horizontal strip | Missing containers; add nesting, then `direction`, then reseed. |
| `could not resolve variable "FOO"` on a label that documents `${FOO}` | `${...}` is substitution syntax everywhere, labels included. Escape it: `"expands \${FOO}"`. |
| A glyph renders as a colour emoji or a broken box | Font coverage. `→ ⇒ ⇄ • — ✓ ✗` are safe; `↔` and `⚠` become emoji, box-drawing characters break. |
| A box is thousands of pixels wide | A `\|md` label — markdown does not wrap and `width` does not constrain it. Use a quoted label with `\n` breaks (`references/authoring.md`). |
| Every connection renders dashed, every shape grey | Theme `303` ("C4") styles it that way by design, which destroys any solid-vs-dashed meaning. For C4 diagrams use theme `0` plus explicit fills (`#08427B` person, `#1168BD` system in scope, grey external). |

## References

- `references/tala.md` — what TALA can do that other engines cannot, seeds, limits,
  when to fall back to elk/dagre.
- `references/authoring.md` — D2 language cheat sheet (verified against d2 0.9.0):
  shapes, connections, containers, styles, classes, vars, imports, boards, special
  shapes.
- `references/cli.md` — every CLI flag, env var, theme id, output format, and the
  `vars.d2-config` block.
- `assets/starter.d2` — a working architecture diagram to copy and edit.
