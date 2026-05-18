#!/usr/bin/env python3
"""
bpm_to_frames.py — generate a beat grid for beat-synced editing.

Given a BPM, fps, and duration (or song path), prints the timeline frame
position of every beat (or every Nth beat). Use the output to place
`<entry>` boundaries that land on beats.

Usage:
  bpm_to_frames.py --bpm 120 --fps 30 --duration 60         # 60 seconds at 120 BPM @ 30 fps
  bpm_to_frames.py --bpm 128 --fps 30 --bars 32             # 32 bars at 128 BPM in 4/4
  bpm_to_frames.py --bpm 90  --fps 30 --bars 16 --per 2     # cut every 2 beats
  bpm_to_frames.py --bpm 120 --fps 24 --duration 30 --csv   # CSV format

The frames printed are absolute timeline positions, suitable for `out=` on
N-th entry and `in=` on (N+1)-th entry (subtract 1 from each break for `out`).
"""
from __future__ import annotations
import argparse, sys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, required=True)
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--beats-per-bar", type=int, default=4)
    ap.add_argument("--per", type=int, default=1, help="cut every N beats")
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--duration", type=float, help="seconds")
    grp.add_argument("--bars", type=int, help="number of bars")
    grp.add_argument("--beats", type=int, help="number of beats")
    ap.add_argument("--csv", action="store_true")
    args = ap.parse_args()

    seconds_per_beat = 60.0 / args.bpm
    frames_per_beat = seconds_per_beat * args.fps

    if args.duration is not None:
        total_beats = int(args.duration / seconds_per_beat)
    elif args.bars is not None:
        total_beats = args.bars * args.beats_per_bar
    else:
        total_beats = args.beats

    print(f"# BPM={args.bpm} fps={args.fps} frames/beat={frames_per_beat:.3f}", file=sys.stderr)
    print(f"# total_beats={total_beats} cut every {args.per} beat(s)", file=sys.stderr)
    print(f"# columns: beat_index, frame_position", file=sys.stderr)

    rows = []
    for i in range(0, total_beats + 1, args.per):
        f = round(i * frames_per_beat)
        rows.append((i, f))

    if args.csv:
        print("beat,frame")
        for i, f in rows:
            print(f"{i},{f}")
    else:
        for i, f in rows:
            print(f"beat={i:<5} frame={f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
