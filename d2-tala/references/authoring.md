# D2 language cheat sheet

Verified against d2 v0.9.0. Every snippet here compiles.

## Basics

```d2
# comment
a                      # a shape, label defaults to the key
b: Backend             # explicit label
a -> b: calls          # connection with a label
a -> b: {style.stroke: "#888"}   # connection with attributes
```

Keys are case-insensitive identifiers; quote anything with special characters:
`"my service (v2)": Service`. `->` `<-` `<->` `--` are the connection operators.

Repeated connections are addressable by index: `(a -> b)[0].style.animated: true`.

## Containers

```d2
backend: Backend {
  svc: Service
  db: Postgres {shape: cylinder}
  svc -> db: query
}
client -> backend.svc          # reference into a container with dots
backend -> backend.svc         # container → descendant: TALA/elk only
```

`_` refers to the parent scope from inside a container. `direction: right` at the
top level sets the global flow; inside a container it is TALA-only.

## Shapes

`rectangle` (default) `square` `page` `parallelogram` `document` `cylinder` `queue`
`package` `step` `callout` `stored_data` `person` `c4-person` `diamond` `oval`
`circle` `hexagon` `cloud` `text` `code` `class` `sql_table` `image`
`sequence_diagram` `hierarchy`

## Styles

Under `style` (or dotted: `style.fill: red`):

`opacity` `stroke` `fill` `fill-pattern` (none/dots/lines/grain/paper) `stroke-width`
`stroke-dash` `border-radius` `shadow` `multiple` `double-border` `3d` (squares only)
`animated` `filled` (edges only), and for text: `font` `font-size` `font-color`
`bold` `italic` `underline` `text-transform` (none/uppercase/lowercase/capitalize).

```d2
api: API {
  style: {
    fill: "#EEF2FF"
    stroke: "#3730A3"
    stroke-width: 2
    border-radius: 6
    shadow: true
  }
}
```

## Other shape keywords

`label` `shape` `icon` `tooltip` `link` `near` `width` `height` `direction`
`top` `left` `constraint` `class` `grid-rows` `grid-columns` `grid-gap`
`vertical-gap` `horizontal-gap`.

```d2
api: API {
  icon: https://icons.terrastruct.com/essentials%2F112-server.svg
  tooltip: stateless
  link: https://runbook.internal/api
}
legend: Legend {shape: text; near: api}       # near an object → TALA only
pinned: Pinned {top: 40; left: 40}            # both required → TALA only
```

`near` constants: `top-left|top-center|top-right|center-left|center-right|
bottom-left|bottom-center|bottom-right`. Labels and icons additionally accept
`outside-*` and `border-*` positions (e.g. `label.near: outside-top-center`).

## Arrowheads

```d2
a -> b: {
  source-arrowhead.shape: diamond
  target-arrowhead: {
    shape: arrow
    label: 1..n
  }
}
```

Arrowhead shapes: `triangle` `arrow` `diamond` `circle` `box` `cf-one` `cf-many`
`cf-one-required` `cf-many-required`. `style.filled: true` fills them.

## Classes and vars

```d2
vars: {
  primary: "#0B6E4F"
  service-name: Checkout
}
classes: {
  svc: {
    shape: rectangle
    style: {fill: "#EEF2FF"; stroke: "#3730A3"}
  }
  ext: {style.stroke-dash: 4}
}

title: ${service-name} platform {style.font-color: ${primary}}
api: API {class: svc}
third: Stripe {class: [svc; ext]}     # list items separated by ; or newlines
```

Globs apply attributes in bulk: `*.style.font-size: 14` (this level),
`**.style.opacity: 0.95` (recursive), and filtered globs like
`*: {&shape: cylinder; style.fill: "#eef"}`.

`${...}` inside a *label* is also a substitution, so a diagram that documents
shell or compose variables fails with `could not resolve variable "LLM_URL"`.
Escape the dollar to print it literally:

```d2
cfg: "expands \${LLM_URL} at container start"
```

## Imports

```d2
# lib.d2 holds:  base: {style.stroke-dash: 3}
node: Node {
  ...@lib.base      # spread the imported map into this scope
}
whole: {...@lib}    # spread a whole file
```

## Boards: layers, scenarios, steps

```d2
main: Main
layers: {
  detail: { a -> b }          # a separate board, drawn on demand
}
scenarios: {
  failure: { main.style.fill: "#fee" }   # inherits the base board, overlays changes
}
steps: {
  one: { x -> y }             # each step inherits the previous one
  two: { y -> z }
}
```

Rendering a multi-board source writes a *directory*: `out/index.svg`,
`out/layers/detail.svg`, … Use `--target 'layers.detail'` for one board,
`--target ''` for the root board only, or `--animate-interval 900` to package the
boards as one animated SVG/GIF.

## Text-heavy shapes

````d2
notes: |md
  ## Notes
  - markdown label
  - **bold**
|

snippet: |go
  func main() {}
|

math: |latex
  \sum_{i=0}^n i^2
|
````

Any language tag that highlight.js knows works for code blocks. Use `|||` or
`|` + a different delimiter when the content itself contains a `|`.

**Markdown labels do not wrap.** A paragraph is measured as one line, and setting
`width` on the shape does *not* constrain it — the box grows to fit, which turns a
few sentences of C4-style description into a several-thousand-pixel-wide diagram.
For multi-line text inside a box, use a quoted label with explicit `\n` breaks:

```d2
stack: "wingman-stack\n[Software System]\n\nTranslates the OpenResponses dialect\nto chat completions." {
  style.font-color: white
}
```

Reserve `|md` for standalone note/legend shapes where the natural width is fine.

## Glyphs

The bundled Source Sans Pro covers the punctuation diagrams usually need —
`→ ⇒ ⇄ • · — – ✓ ✗` all render as text. Two traps: a few codepoints (`↔`, `⚠`
among them) are picked up by the emoji font and come out as colour emoji at the
wrong size, and box-drawing characters (`┌─┐`) render incompletely. When a glyph
looks wrong in the PNG, swap it for an ASCII equivalent or one from the list
above rather than fighting it — or supply a full font with `--font-regular`.

## SQL tables and classes

```d2
orders: Orders {
  shape: sql_table
  id: int {constraint: primary_key}
  email: varchar
  org_id: int {constraint: foreign_key}
}
model: Payment {
  shape: class
  +amount: decimal          # + public, - private, # protected
  -secret: string
  charge(token: string): Receipt
}
orders.org_id -> model      # connect a specific column
```

## Sequence diagrams

```d2
seq: Checkout flow {
  shape: sequence_diagram
  user: User
  api: API
  db: DB
  user -> api: POST /checkout
  api -> db: insert
  db -> api: ok
  api -> user: 201
}
```

Order of declaration is the left-to-right actor order. Spans, notes and self-calls
follow the same nesting rules as normal containers.

## Grids

```d2
regions: Regions {
  grid-rows: 2
  grid-columns: 2
  grid-gap: 20
  eu: EU
  us: US
  ap: APAC
  sa: LATAM
}
```

Grid children are placed by the grid layout, not by the layout engine.
