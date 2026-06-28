#!/usr/bin/env bash
# render.sh — final-quality render with sensible defaults.
# Usage: render.sh project.mlt [out_path]
#
# Defaults: 1080p (whatever the project profile is), H.264 crf=20 preset=medium,
# AAC 192k, mp4 with faststart for web playback.
#
# Override any consumer property by setting env vars:
#   CRF=18 PRESET=slow render.sh project.mlt out.mp4
#   VCODEC=libx265 render.sh project.mlt out.mp4
#   VCODEC=h264_videotoolbox render.sh project.mlt out.mp4   # macOS hw encoder

set -euo pipefail

if [ $# -lt 1 ]; then
  echo "usage: $0 <project.mlt> [out_path]" >&2
  exit 2
fi

INPUT="$1"
OUT="${2:-$(basename "${INPUT%.mlt}").mp4}"

VCODEC="${VCODEC:-libx264}"
ACODEC="${ACODEC:-aac}"
CRF="${CRF:-20}"
PRESET="${PRESET:-medium}"
PIX_FMT="${PIX_FMT:-yuv420p}"
AB="${AB:-192k}"

if [ ! -f "$INPUT" ]; then
  echo "error: project not found: $INPUT" >&2
  exit 1
fi

if ! command -v melt >/dev/null 2>&1; then
  echo "error: melt not installed. See SKILL.md Installation section." >&2
  exit 1
fi

# Validate first (skip if validator missing)
if [ -x "$(dirname "$0")/validate_mlt.py" ]; then
  if ! python3 "$(dirname "$0")/validate_mlt.py" "$INPUT" --warn-only; then
    echo "warning: MLT validation script failed" >&2
  fi
fi

INPUT_ABS="$(cd "$(dirname "$INPUT")" && pwd)/$(basename "$INPUT")"
OUT_ABS="${OUT}"
case "$OUT_ABS" in
  /*) ;;
  *) OUT_ABS="$(pwd)/$OUT_ABS" ;;
esac

# Run melt from the project's directory so relative resource paths resolve.
cd "$(dirname "$INPUT_ABS")"

echo "rendering: $INPUT_ABS -> $OUT_ABS (vcodec=$VCODEC, crf=$CRF, preset=$PRESET)"
if ! melt "$(basename "$INPUT_ABS")" -consumer avformat:"$OUT_ABS" \
  vcodec="$VCODEC" \
  acodec="$ACODEC" \
  crf="$CRF" \
  preset="$PRESET" \
  pix_fmt="$PIX_FMT" \
  ab="$AB" \
  movflags=+faststart \
  -progress; then
  echo "error: melt render failed" >&2
  exit 1
fi

if [ ! -f "$OUT_ABS" ]; then
  echo "error: render produced no output file: $OUT_ABS" >&2
  exit 1
fi

echo "done: $OUT"
ls -lh "$OUT_ABS"
