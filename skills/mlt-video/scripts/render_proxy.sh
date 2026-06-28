#!/usr/bin/env bash
# render_proxy.sh — fast 480p H.264 proxy render for previewing an MLT project.
# Usage: render_proxy.sh project.mlt [out_path]
#
# The proxy intentionally trades quality for speed: low resolution, fast preset.
# Use this BEFORE the full render to confirm structure, framing, and timing.

set -euo pipefail

# shellcheck source=_render_lib.sh
source "$(dirname "$0")/_render_lib.sh"

parse_render_args "$0" "$@"
OUT="${OUT:-/tmp/$(basename "${INPUT%.mlt}")_proxy.mp4}"

check_prerequisites
resolve_paths

echo "rendering proxy: $INPUT_ABS -> $OUT_ABS"
melt "$(basename "$INPUT_ABS")" -consumer avformat:"$OUT_ABS" \
  vcodec=libx264 \
  acodec=aac \
  crf=28 \
  preset=ultrafast \
  pix_fmt=yuv420p \
  s=854x480 \
  ab=128k \
  -progress

print_done
