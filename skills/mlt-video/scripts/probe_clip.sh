#!/usr/bin/env bash
# probe_clip.sh — print clip metadata as key=value pairs suitable for parsing.
# Usage: probe_clip.sh /abs/path/to/clip.mp4
#
# Output keys: path, duration_seconds, fps, frames, width, height, has_audio
#
# Requires: ffprobe (part of ffmpeg). Install with: brew install ffmpeg

set -euo pipefail

if [ $# -lt 1 ]; then
  echo "usage: $0 <path-to-media-file>" >&2
  exit 2
fi

INPUT="$1"
if [ ! -f "$INPUT" ]; then
  echo "error: file not found: $INPUT" >&2
  exit 1
fi

if ! command -v ffprobe >/dev/null 2>&1; then
  echo "error: ffprobe not installed. brew install ffmpeg (or your distro equivalent)" >&2
  exit 1
fi

# Get the first video stream's info as JSON and pipe to Python via stdin
# (avoids interpolating ffprobe output into a heredoc, which would allow
# code injection if metadata contained Python string-closing sequences).
{
  ffprobe -v error -select_streams v:0 -show_streams -show_format -of json "$INPUT" 2>/dev/null || echo '{}'
  printf '\n---JSON_BOUNDARY---\n'
  ffprobe -v error -select_streams a:0 -show_streams -of json "$INPUT" 2>/dev/null || echo '{}'
} | python3 -c '
import json, sys, os

raw = sys.stdin.read()
parts = raw.split("\n---JSON_BOUNDARY---\n", 1)
video_raw = parts[0].strip() if len(parts) > 0 else ""
audio_raw = parts[1].strip() if len(parts) > 1 else ""

video = json.loads(video_raw) if video_raw else {}
audio = json.loads(audio_raw) if audio_raw else {}

vs_list = video.get("streams", [])
vs = vs_list[0] if vs_list else {}
fmt = video.get("format", {})

duration = float(fmt.get("duration", 0) or vs.get("duration", 0) or 0)

# fps from r_frame_rate "num/den"
rfr = vs.get("r_frame_rate", "0/1")
try:
    num, den = rfr.split("/")
    fps = float(num) / float(den) if float(den) else 0
except Exception:
    fps = 0

# frame count: prefer nb_frames if present, else duration*fps
nb = vs.get("nb_frames")
if nb and nb.isdigit() and int(nb) > 0:
    frames = int(nb)
else:
    frames = int(round(duration * fps)) if fps else 0

width = vs.get("width", 0)
height = vs.get("height", 0)

has_audio = 1 if audio.get("streams") else 0

input_path = sys.argv[1]
print(f"path={input_path}")
print(f"duration_seconds={duration:.3f}")
print(f"fps={fps:.3f}")
print(f"frames={frames}")
print(f"width={width}")
print(f"height={height}")
print(f"has_audio={has_audio}")
' "$INPUT"
