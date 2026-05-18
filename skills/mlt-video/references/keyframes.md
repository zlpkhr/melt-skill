# Keyframes & animated properties

Many MLT filter/transition properties support animation: the value changes over time. The syntax is a single string with semicolon-separated keyframes.

## Grammar

```
keyframes := keyframe (";" keyframe)*
keyframe  := position operator value
operator  := "="    (linear interpolation)
           | "~="   (smooth Catmull-Rom spline)
           | "|="   (discrete / step — no interpolation)
position  := <int frame>
           | "-" <int>            (relative to end: -1 = last frame)
           | <HH:MM:SS.mmm>       (clock format, fps-aware)
           | <timecode>           (HH:MM:SS:FF)
value     := <number>
           | <rect string>        (X/Y:WxH[:opacity])
           | <color>              (#rrggbb or #aarrggbb)
           | <string>             (discrete only)
```

Frame positions are absolute within the filter/transition's `in..out` range (not the whole timeline). Position `0` means the filter's `in` frame. Position `-1` means the filter's `out` frame.

## Examples

### Linear ramp from 0 to 1 over the filter's range

```
0=0; -1=1
```

### Hold at 0 for 30 frames, then ramp to 1

```
0=0; 30=0; -1=1
```

### Smooth in and out

```
0~=0; 30~=1; -30~=1; -1~=0
```

### Discrete state change

```
0|=0; 24|=1
```

The value jumps from 0 to 1 at frame 24, with no interpolation.

### Mixed operators (from the MLT docs)

```
0|=50; 50|=100; 100=200; 200~=60; -7:00~=180; -2:00~=100; -1=220
```

## Property types that animate

- **Integer** and **floating point**: e.g., `volume.gain`, `brightness.level`, `affine.opacity`.
- **`mlt_rect`** (`X/Y:WxH` or `X/Y:WxH:opacity`): geometry for `affine`, `qtblend`, `composite`. Replaces the legacy `mlt_geometry`. Position and size accept `%` for percentages of the frame.
- **Colors**: discrete-only.
- **Strings**: discrete-only.

## Rect (geometry) strings

The `rect` property is the most commonly animated. Format:

```
X/Y:WxH[:opacity]
```

Where each of X, Y, W, H, opacity can be:
- A pixel value (`100`)
- A percentage of the frame (`50%`)
- Implicitly inherited from the previous keyframe (omitted segments)

`opacity` is 0–100 or 0.0–1.0 depending on the service; check the specific service docs.

Common patterns:

| Description | Rect string |
|---|---|
| Full frame | `0/0:100%x100%` |
| Top-left quadrant | `0/0:50%x50%` |
| Centered 50% | `25%/25%:50%x50%` |
| Top-right thumbnail | `75%/5%:20%x20%` |
| Lower-third strip | `0/75%:100%x20%` |
| Off-screen right | `100%/0:100%x100%` |
| Off-screen left | `-100%/0:100%x100%` |

### Ken Burns (slow pan + zoom)

Applied to an `affine` filter or `qtblend` transition over an image:

```
0=0/0:100%x100%; -1=10%/5%:80%x80%
```

Starts full-frame, ends slightly zoomed and panned.

### Push wipe (from the demo)

```
rect="0=0/0:100%x100%:100%; -1=100%/0:100%x100%:100%"
```

The B track pushes in from the right edge.

### Title slide-in (from `mlt_title_over_gfx`)

```
rect="0=0/75%:100%x20%:0; 24=0/75%:100%x20%:100%; -25=0/75%:100%x20%:100%; -1=0/75%:100%x20%:0"
```

Fade in over 24 frames, hold, fade out over the last 25 frames.

## Volume keyframes (audio fade)

Two ways. The classic CLI form uses `gain` and `end`:

```xml
<filter mlt_service="volume" in="0" out="29">
  <property name="gain">0</property>
  <property name="end">1.0</property>
</filter>
```

The animated-property form:

```xml
<filter mlt_service="volume" in="0" out="-1">
  <property name="level">0=0; 30=1; -30=1; -1=0</property>
</filter>
```

The `level` property accepts the keyframe string; useful when you want non-linear fades or holds.

## Common pitfalls

- **Position 0 is the filter's `in`, not the global timeline frame 0.** A filter with `in=60 out=89` and keyframes `0=...; -1=...` animates over timeline frames 60..89.
- **Whitespace is allowed** between keyframes but not inside a single keyframe expression.
- **Discrete operator `|=` is required for strings** — linear/spline don't make sense.
- **Percentages and pixels can be mixed**, but be careful: `100%/0:1920x1080` is different from `100%/0:100%x100%`.
- **Use `~=` sparingly.** Catmull-Rom can overshoot near sharp transitions.
