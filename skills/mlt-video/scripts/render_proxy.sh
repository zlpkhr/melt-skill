#!/usr/bin/env bash
# render_proxy.sh — fast 480p H.264 proxy render for previewing an MLT project.
# Usage: render_proxy.sh project.mlt [out_path]
#
# The proxy intentionally trades quality for speed: low resolution, fast preset.
# Use this BEFORE the full render to confirm structure, framing, and timing.

set -euo pipefail

if [ $# -lt 1 ]; then
  echo "usage: $0 <project.mlt> [out_path]" >&2
  exit 2
fi

INPUT="$1"
OUT="${2:-/tmp/$(basename "${INPUT%.mlt}")_proxy.mp4}"

if [ ! -f "$INPUT" ]; then
  echo "error: project not found: $INPUT" >&2
  exit 1
fi

if ! command -v melt >/dev/null 2>&1; then
  echo "error: melt not installed. See skill SKILL.md Installation section." >&2
  exit 1
fi

INPUT_ABS="$(cd "$(dirname "$INPUT")" && pwd)/$(basename "$INPUT")"
OUT_ABS="${OUT}"
case "$OUT_ABS" in
  /*) ;;
  *) OUT_ABS="$(pwd)/$OUT_ABS" ;;
esac

# Run melt from the project's directory so relative resource paths resolve.
cd "$(dirname "$INPUT_ABS")"

echo "rendering proxy: $INPUT_ABS -> $OUT_ABS"
if ! melt "$(basename "$INPUT_ABS")" -consumer avformat:"$OUT_ABS" \
  vcodec=libx264 \
  acodec=aac \
  crf=28 \
  preset=ultrafast \
  pix_fmt=yuv420p \
  s=854x480 \
  ab=128k \
  -progress; then
  echo "error: melt proxy render failed" >&2
  exit 1
fi

if [ ! -f "$OUT_ABS" ]; then
  echo "error: proxy render produced no output file: $OUT_ABS" >&2
  exit 1
fi

echo "done: $OUT"
ls -lh "$OUT_ABS"
