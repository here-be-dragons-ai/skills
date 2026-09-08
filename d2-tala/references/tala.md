# TALA

TALA is D2's native layout and edge-routing engine, designed for software
architecture diagrams. Source lives in the D2 repo under
`d2layouts/d2talalayout/` and is covered by D2's own license.

**Since d2 v0.9.0 (2026-09-07) TALA is bundled.** Earlier releases required the
separate closed-source `d2plugin-tala` binary with a license key and a watermark on
the free tier — that is history. The official installer now *rejects* the old
`--tala` flag. Verify with `d2 layout`, which must list:

```
tala (bundled) - TALA is D2's native layout and edge-routing engine.
```

## Selecting it

| Where | How |
| --- | --- |
| CLI flag | `d2 --layout=tala in.d2 out.svg` |
| Environment | `D2_LAYOUT=tala d2 in.d2 out.svg` |
| In source (preferred, travels with the file) | `vars: { d2-config: { layout-engine: tala } }` |

## What TALA supports that dagre/elk do not

`d2` refuses to compile these with an engine that lacks the feature, so the error
message is your reminder to switch back to TALA.

| Feature | dagre | elk | tala |
| --- | --- | --- | --- |
| `near: <other object>` (position relative to a node) | no | no | **yes** |
| `top` / `left` locked positions | no | no | **yes** |
| `width` / `height` on containers | no | yes | **yes** |
| container → descendant connections | no | yes | **yes** |
| self-loop on a container | no | yes | **yes** |
| `direction` per container | no | no | **yes** |
| engine routes its own edges | no | no | **yes** |

Notes:

- `near` with a *constant* (`top-center`, `bottom-left`, …) works on every engine;
  only object references are TALA-only.
- `near: <object>` is placed *after* the main layout, so it does not participate
  in it. For a small legend or note that is what you want; for a large node it
  regularly lands far from its anchor and stretches the canvas — a wide callout
  pushed one real diagram from 1220 px to 4724 px tall. When the "note" is big,
  connect it with an ordinary edge instead (`target-arrowhead.shape: none` plus a
  dashed stroke reads like an annotation) and let TALA place it.
- `top` and `left` must be set together — one without the other is an error.
- Grid diagrams (`grid-rows` / `grid-columns`) and sequence diagrams get their own
  dedicated layout in D2 regardless of the selected engine; TALA lays out everything
  around them.

## Seeds

TALA runs several deterministic attempts and deterministically selects the best
complete result. Different seeds produce genuinely different arrangements, which
makes reseeding the first and cheapest fix for an ugly layout.

- Default: `1,2,3`.
- CLI: `d2 --layout=tala --tala-seeds 7,11,23 in.d2 out.svg` (commas).
- Environment: `D2_TALA_SEEDS=7,11,23`.
- In source, and this **takes precedence over the flag**:

  ```d2
  vars: {
    d2-config: {
      layout-engine: tala
      data: {
        tala-seeds: [7; 11; 23]
      }
    }
  }
  ```

  D2 lists are separated by `;` or newlines. `[7, 11, 23]` parses as the single
  string `7, 11, 23` and fails with `invalid tala seed at index 0`.
- Duplicates are dropped in first-seen order; at most 16 unique attempts, at most 64
  raw entries. More seeds cost proportionally more CPU (attempts run concurrently,
  bounded by core count).
- Seeds only change *layout*, never semantics. Freezing a winning seed set in the
  source keeps rendered output stable across machines and CI.

## Engine limits

Preflight rejects graphs beyond these, with a clear error:

| Limit | Value |
| --- | --- |
| nodes | 10,000 |
| edges | 50,000 |
| nesting depth | 256 |
| aggregate route points | 1,000,000 |

Real diagrams hit readability limits long before these. Past roughly 40–60 visible
nodes on one board, split into `layers` instead.

## When not to use TALA

- **Strict layered flow** — a decision tree, a build pipeline, a state machine where
  rank order *is* the message: `dagre` produces tighter, more conventional layered
  output.
- **Port-oriented / orthogonal node-link diagrams** — `elk` (Eclipse Layout Kernel,
  layered algorithm) is the closest match to classic EA tooling output.
- **Reproducing an existing rendered diagram** — whatever engine produced it.

Switching engines is a legitimate last resort, not the first response to a crowded
picture. Fix the model first (containers, fewer redundant edges), then reseed.
