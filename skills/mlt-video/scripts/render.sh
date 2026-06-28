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

# shellcheck source=_render_lib.sh
source "$(dirname "$0")/_render_lib.sh"

parse_render_args "$0" "$@"
OUT="${OUT:-$(basename "${INPUT%.mlt}").mp4}"

VCODEC="${VCODEC:-libx264}"
ACODEC="${ACODEC:-aac}"
CRF="${CRF:-20}"
PRESET="${PRESET:-medium}"
PIX_FMT="${PIX_FMT:-yuv420p}"
AB="${AB:-192k}"

check_prerequisites
run_validation
resolve_paths

echo "rendering: $INPUT_ABS -> $OUT_ABS (vcodec=$VCODEC, crf=$CRF, preset=$PRESET)"
melt "$(basename "$INPUT_ABS")" -consumer avformat:"$OUT_ABS" \
  vcodec="$VCODEC" \
  acodec="$ACODEC" \
  crf="$CRF" \
  preset="$PRESET" \
  pix_fmt="$PIX_FMT" \
  ab="$AB" \
  movflags=+faststart \
  -progress

print_done
