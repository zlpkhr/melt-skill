#!/usr/bin/env bash
# _render_lib.sh — shared helpers for render.sh and render_proxy.sh.
# Source this file; do not execute directly.

# Parse the common arguments: <project.mlt> [out_path]
# Sets: INPUT, OUT (caller may override OUT before calling resolve_paths).
parse_render_args() {
  local caller_name="$1"
  if [ $# -lt 2 ]; then
    echo "usage: $caller_name <project.mlt> [out_path]" >&2
    exit 2
  fi
  INPUT="$2"
  OUT="${3:-}"
}

# Verify the input .mlt file exists and melt is installed.
check_prerequisites() {
  if [ ! -f "$INPUT" ]; then
    echo "error: project not found: $INPUT" >&2
    exit 1
  fi
  if ! command -v melt >/dev/null 2>&1; then
    echo "error: melt not installed. See SKILL.md Installation section." >&2
    exit 1
  fi
}

# Run the validator in warn-only mode if available.
run_validation() {
  if [ -x "$(dirname "$0")/validate_mlt.py" ]; then
    python3 "$(dirname "$0")/validate_mlt.py" "$INPUT" --warn-only || true
  fi
}

# Resolve INPUT and OUT to absolute paths, then cd into the project directory.
# Sets: INPUT_ABS, OUT_ABS. Changes CWD to the project's directory.
resolve_paths() {
  INPUT_ABS="$(cd "$(dirname "$INPUT")" && pwd)/$(basename "$INPUT")"
  OUT_ABS="${OUT}"
  case "$OUT_ABS" in
    /*) ;;
    *) OUT_ABS="$(pwd)/$OUT_ABS" ;;
  esac
  cd "$(dirname "$INPUT_ABS")"
}

# Print the final status after melt finishes.
print_done() {
  echo "done: $OUT"
  ls -lh "$OUT"
}
