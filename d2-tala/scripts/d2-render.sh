#!/usr/bin/env bash
# Render a D2 source file with the TALA layout engine (bundled in d2 >= 0.9.0).
#
#   d2-render.sh --doctor
#   d2-render.sh diagram.d2                     # -> diagram.svg + diagram.png
#   d2-render.sh --formats svg diagram.d2
#   d2-render.sh --seeds 7,11,23 diagram.d2
#   d2-render.sh --watch diagram.d2
#
# Everything after `--` is passed through to d2 verbatim.
set -euo pipefail

MIN_VERSION="0.9.0"
LAYOUT="tala"
FORMATS="svg,png"
OUTDIR=""
SEEDS=""
THEME=""
DARK_THEME=""
PAD=""
SCALE=""
TARGET=""
SKETCH=0
CENTER=0
WATCH=0
DOCTOR=0
INPUT=""
PASSTHRU=()

usage() {
  sed -n '2,10p' "$0" | sed 's/^# \{0,1\}//'
  cat <<'EOF'

Options:
  --doctor            check the toolchain (d2 present, >= 0.9.0, tala available) and exit
  --formats LIST      comma separated output formats (default: svg,png)
                      svg png pdf pptx gif txt
  --out-dir DIR       write outputs to DIR instead of next to the input
  --seeds LIST        TALA layout seeds, e.g. 7,11,23 (default: 1,2,3)
  --layout NAME       layout engine override: tala (default) | elk | dagre
  --theme N           theme id (see references/cli.md)
  --dark-theme N      theme id used in dark mode
  --pad N             padding in px (d2 default: 100)
  --scale F           output scale, e.g. 1 to disable SVG fit-to-screen
  --target EXPR       board target, e.g. '' for root only or 'layers.detail'
  --sketch            hand-drawn look
  --center            center the SVG in its viewbox
  --watch             live-reload server (single format, browser opens)
  -h, --help          this help
EOF
}

die() { printf 'd2-render: %s\n' "$*" >&2; exit 1; }

find_d2() {
  if command -v d2 >/dev/null 2>&1; then command -v d2; return 0; fi
  for c in /opt/homebrew/bin/d2 /usr/local/bin/d2 "$HOME/.local/bin/d2" "$HOME/go/bin/d2"; do
    [ -x "$c" ] && { printf '%s\n' "$c"; return 0; }
  done
  return 1
}

version_ok() { # $1 = found version
  [ "$(printf '%s\n%s\n' "$MIN_VERSION" "$1" | sort -V | head -1)" = "$MIN_VERSION" ]
}

doctor() {
  local d2 ver rc=0
  if ! d2=$(find_d2); then
    cat >&2 <<EOF
FAIL  d2 not found in PATH
      install:  brew install d2
                curl -fsSL https://d2lang.com/install.sh | sh -s --
EOF
    return 1
  fi
  printf 'OK    d2 binary: %s\n' "$d2"

  ver=$("$d2" --version 2>/dev/null | tr -d 'v[:space:]')
  if version_ok "$ver"; then
    printf 'OK    version: %s (>= %s, TALA is bundled)\n' "$ver" "$MIN_VERSION"
  else
    printf 'FAIL  version: %s — TALA is bundled from d2 %s onwards. Upgrade: brew upgrade d2\n' "$ver" "$MIN_VERSION" >&2
    rc=1
  fi

  if "$d2" layout 2>/dev/null | grep -q '^tala '; then
    printf 'OK    tala layout engine available\n'
  else
    printf 'FAIL  `d2 layout` does not list tala\n' >&2
    rc=1
  fi
  return $rc
}

while [ $# -gt 0 ]; do
  case "$1" in
    --doctor) DOCTOR=1; shift ;;
    --formats) FORMATS="${2:?--formats needs a value}"; shift 2 ;;
    --out-dir) OUTDIR="${2:?--out-dir needs a value}"; shift 2 ;;
    --seeds) SEEDS="${2:?--seeds needs a value}"; shift 2 ;;
    --layout) LAYOUT="${2:?--layout needs a value}"; shift 2 ;;
    --theme) THEME="${2:?--theme needs a value}"; shift 2 ;;
    --dark-theme) DARK_THEME="${2:?--dark-theme needs a value}"; shift 2 ;;
    --pad) PAD="${2:?--pad needs a value}"; shift 2 ;;
    --scale) SCALE="${2:?--scale needs a value}"; shift 2 ;;
    --target) TARGET="${2:?--target needs a value}"; shift 2 ;;
    --sketch) SKETCH=1; shift ;;
    --center) CENTER=1; shift ;;
    --watch) WATCH=1; shift ;;
    -h|--help) usage; exit 0 ;;
    --) shift; PASSTHRU+=("$@"); break ;;
    -*) die "unknown option: $1 (use -- to pass flags through to d2)" ;;
    *) [ -n "$INPUT" ] && die "only one input file supported, got '$INPUT' and '$1'"; INPUT="$1"; shift ;;
  esac
done

if [ "$DOCTOR" = 1 ]; then doctor; exit $?; fi
[ -n "$INPUT" ] || { usage >&2; exit 2; }
[ -f "$INPUT" ] || die "input file not found: $INPUT"

D2=$(find_d2) || die "d2 not found — run '$0 --doctor' for install hints"
VER=$("$D2" --version 2>/dev/null | tr -d 'v[:space:]')
if [ "$LAYOUT" = tala ] && ! version_ok "$VER"; then
  die "d2 $VER is too old for bundled TALA (need >= $MIN_VERSION) — run '$0 --doctor'"
fi

args=(--layout="$LAYOUT")
[ -n "$SEEDS" ] && [ "$LAYOUT" = tala ] && args+=(--tala-seeds "$SEEDS")
[ -n "$THEME" ] && args+=(--theme "$THEME")
[ -n "$DARK_THEME" ] && args+=(--dark-theme "$DARK_THEME")
[ -n "$PAD" ] && args+=(--pad "$PAD")
[ -n "$SCALE" ] && args+=(--scale "$SCALE")
[ -n "$TARGET" ] && args+=(--target "$TARGET")
[ "$SKETCH" = 1 ] && args+=(--sketch)
[ "$CENTER" = 1 ] && args+=(--center)
[ ${#PASSTHRU[@]} -gt 0 ] && args+=("${PASSTHRU[@]}")

base=$(basename "$INPUT"); base="${base%.d2}"
dir="${OUTDIR:-$(dirname "$INPUT")}"
[ -d "$dir" ] || mkdir -p "$dir"

if [ "$WATCH" = 1 ]; then
  first="${FORMATS%%,*}"
  echo "d2-render: watching $INPUT -> $dir/$base.$first (ctrl-c to stop)"
  exec "$D2" --watch "${args[@]}" "$INPUT" "$dir/$base.$first"
fi

# Fail early with a parser error instead of a half-written file.
log=$(mktemp -t d2-render); trap 'rm -f "$log"' EXIT
run() { if ! "$D2" "$@" >"$log" 2>&1; then cat "$log" >&2; exit 1; fi; }

run validate "$INPUT"

written=()
IFS=',' read -r -a fmts <<< "$FORMATS"
for fmt in "${fmts[@]}"; do
  fmt="${fmt// /}"
  [ -n "$fmt" ] || continue
  case "$fmt" in
    svg|png|pdf|pptx|gif|txt) ;;
    ascii) fmt=txt ;;
    *) die "unsupported format: $fmt" ;;
  esac
  out="$dir/$base.$fmt"
  run "${args[@]}" "$INPUT" "$out"
  written+=("$out")
done

echo "d2-render: layout=$LAYOUT${SEEDS:+ seeds=$SEEDS} d2=$VER"
for f in "${written[@]}"; do
  if [ -f "$f" ]; then
    printf '  %s (%s)\n' "$f" "$(wc -c <"$f" | tr -d ' ') bytes"
  else
    # multi-board diagrams expand into a directory named after the output
    printf '  %s/ (multi-board output)\n' "${f%.*}"
  fi
done
