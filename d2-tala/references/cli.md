# d2 CLI reference (v0.9.0)

```
d2 [flags] file.d2 [file.svg | file.png | file.pdf | file.pptx | file.gif | file.txt]
d2 layout [name]      list layout engines / show engine help and its flags
d2 fmt file.d2 ...    format in place
d2 validate file.d2   parse + compile check, no output
d2 themes             list theme ids
d2 play file.d2       open in the online playground
```

Output defaults to `file.svg`. `-` means stdin/stdout; when writing to stdout, set
`--stdout-format svg|png|ascii|txt|pdf|pptx|gif`.

## Flags

| Flag | Env | Default | Notes |
| --- | --- | --- | --- |
| `-l, --layout` | `D2_LAYOUT` | `dagre` | `tala` \| `elk` \| `dagre` |
| `--tala-seeds` | `D2_TALA_SEEDS` | `1,2,3` | TALA only; source `tala-seeds` wins |
| `-t, --theme` | `D2_THEME` | `0` | see ids below |
| `--dark-theme` | `D2_DARK_THEME` | unset | used when the viewer is in dark mode |
| `-s, --sketch` | `D2_SKETCH` | false | hand-drawn look |
| `--pad` | `D2_PAD` | `100` | px around the diagram |
| `-c, --center` | `D2_CENTER` | false | center SVG in the viewbox |
| `--scale` | `SCALE` | `-1` | `-1` = SVG fits screen; `1` disables fitting |
| `--target` | | `*` | `''` root only, `layers.x`, `layers.x.*` |
| `--animate-interval` | `D2_ANIMATE_INTERVAL` | `0` | ms per board; SVG/GIF only |
| `-w, --watch` | `D2_WATCH` | false | live reload server (`--host`, `--port`, `--browser`) |
| `--timeout` | `D2_TIMEOUT` | `120` | seconds; raise for large diagrams |
| `-b, --bundle` | `D2_BUNDLE` | true | inline assets into the SVG |
| `--force-appendix` | `D2_FORCE_APPENDIX` | false | tooltip/link appendix also for SVG |
| `--no-xml-tag` | `D2_NO_XML_TAG` | false | for inline HTML embedding |
| `--salt` | | | unique element ids when embedding several SVGs in one page |
| `--omit-version` | `OMIT_VERSION` | false | drop the d2 version stamp |
| `--check` | `D2_CHECK` | false | verify formatting only |
| `--ascii-mode` | `D2_ASCII_MODE` | `extended` | `standard` for pure ASCII output |
| `-d, --debug` | `DEBUG` | false | debug logs |
| `--font-regular/-italic/-bold/-semibold/-mono[-bold\|-italic\|-semibold]` | `D2_FONT_*` | | paths to `.ttf` |

## Themes

Light: Neutral Default `0`, Neutral Grey `1`, Flagship Terrastruct `3`,
Cool Classics `4`, Mixed Berry Blue `5`, Grape Soda `6`, Aubergine `7`,
Colorblind Clear `8`, Vanilla Nitro Cola `100`, Orange Creamsicle `101`,
Shirley Temple `102`, Earth Tones `103`, Everglade Green `104`,
Buttered Toast `105`, Terminal `300`, Terminal Grayscale `301`, Origami `302`,
C4 `303`.

Dark: Dark Mauve `200`, Dark Flagship Terrastruct `201`.

## In-source configuration

`vars.d2-config` is read at compile time and travels with the file; CLI flags
override it, except `tala-seeds`, where the source wins.

```d2
vars: {
  d2-config: {
    layout-engine: tala
    theme-id: 3
    dark-theme-id: 200
    pad: 40
    sketch: false
    center: false
    data: {
      tala-seeds: [7; 11; 23]
    }
  }
}
```

## Output formats

| Format | Notes |
| --- | --- |
| `svg` | default; interactive tooltips/links; smallest diff footprint |
| `png` | built-in renderer since 0.9.0 — no headless browser needed; up to 32768 px/side |
| `pdf`, `pptx` | one page/slide per board |
| `gif` | requires `--animate-interval`; several hundred ms per frame to encode |
| `txt` | ASCII/Unicode art, controlled by `--ascii-mode` |

Multi-board sources (`layers`/`scenarios`/`steps`) write a directory instead of a
single file: `out/index.svg`, `out/steps/one.svg`, …

Rough timings on an M-series Mac for a ~15-node diagram: SVG ~20 ms, PNG ~30 ms,
PDF ~40 ms, GIF ~800 ms.
