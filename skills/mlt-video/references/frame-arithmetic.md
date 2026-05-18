# Frame arithmetic in MLT

Everything in MLT XML is in *frames*. There are no seconds. Knowing how to translate between human time and frames is half the battle.

## The single most important rule

`in` and `out` are **inclusive on both ends**. A clip with `in=0` and `out=29` is **30 frames long**, not 29.

To express a duration `D` (in frames):

```
out = in + D - 1
```

If you want a 1-second clip in a 30 fps project:

```
in = 0
out = 29     # 30 frames inclusive
```

## Conversion table (project at 30 fps progressive)

| Time | Frames | `in=0` `out=` |
|---|---|---|
| 1 frame | 1 | `out=0` |
| 1 second | 30 | `out=29` |
| 2 seconds | 60 | `out=59` |
| 5 seconds | 150 | `out=149` |
| 10 seconds | 300 | `out=299` |
| 30 seconds | 900 | `out=899` |
| 1 minute | 1800 | `out=1799` |
| 5 minutes | 9000 | `out=8999` |

At 24 fps: multiply by 24. At 25 fps: by 25. At 60 fps: by 60.

For NTSC-fractional rates (23.976, 29.97, 59.94):

| Time | Frames @ 23.976 | Frames @ 29.97 | Frames @ 59.94 |
|---|---|---|---|
| 1 second | 24 | 30 | 60 |
| 10 seconds | 240 | 300 | 600 |
| 1 minute | 1438 | 1798 | 3596 |
| 1 hour | 86314 | 107892 | 215784 |

(The math: at 29.97 fps the frame count for 1 hour is `30000/1001 × 3600 = 107892.107...` ≈ 107892.)

## Clip-relative vs timeline-absolute

- `<producer in/out>`: clip-relative range to expose from the source. Best left unset; use `<entry in/out>` instead.
- `<entry in/out>`: clip-relative — which frames of the *producer* to place on the timeline.
- `<transition in/out>`, `<filter in/out>`: timeline-absolute — what *timeline* frames the effect is active on.
- Keyframe positions inside an animated property: relative to the filter/transition's own `in..out` range, with `0` = the filter's `in` and `-1` = the filter's `out`.

This is the most common source of "my fade lands in the wrong place" bugs.

## Probing a source file

Before placing a clip, know its frame count at the project fps. Use the bundled script:

```bash
scripts/probe_clip.sh /abs/path/to/clip.mp4
```

It prints something like:

```
path=/abs/path/to/clip.mp4
duration_seconds=12.345
fps=29.97
frames_at_source_fps=370
width=1920
height=1080
has_audio=1
```

If the project fps differs from the source fps, MLT will normalize. The *placement* math uses the project fps, since that's what the timeline runs at.

## Negative positions

A position `-N` means "N frames before the end" of the enclosing range. Inside a keyframe string, `-1` is the last frame, `-30` is 30 frames before the last. Inside `<entry>` and `<filter>` attributes, negative `out` is interpreted similarly.

`out="-1"` on an entry means "use the producer all the way to its end." Useful when you don't know or care about the exact duration.

## Common pitfalls

- **Off-by-one**: 30 frames spans `in=0` to `out=29`. If you write `out=30`, that's 31 frames.
- **Conflating producer in/out with entry in/out**: putting `in/out` on the producer constrains the source globally; putting it on the entry only affects that one timeline slot. Prefer the entry.
- **Forgetting to convert seconds**: never put seconds in `in`/`out`. Always frames.
- **Mixing source-fps and project-fps frames**: an input clip at 60 fps has `2× the frame count` of the same wall-clock duration at 30 fps. The timeline uses *project* frame counts.
