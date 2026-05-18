# Utilities — crop, freeze, format conversion, etc.

The miscellaneous toolbox.

## Cropping

### `crop` — fixed-pixel crop

Crops left/right/top/bottom by integer pixels. Use to remove letterbox bars or chyron areas.

| Parameter | Effect |
|---|---|
| `left`, `right`, `top`, `bottom` | Pixels to crop from each edge |
| `center` | `1` to keep the crop centered |
| `use_profile` | `1` to crop in profile units, `0` in source pixels |

### `qtcrop` — Qt-based crop with optional rounded corners

Like `crop` but supports `rect` (animatable) and corner-rounding properties. Use when you want an animated crop or rounded edges.

## Freeze frame

### `freeze` — hold a specific frame

Replaces a clip's playback with a held frame:

| Parameter | Effect |
|---|---|
| `frame` | Which frame to freeze on |
| `freeze_before` | Hold from `frame` backward (before runs forward, then freezes) |
| `freeze_after` | Hold from `frame` forward |

For a "screenshot the action and hold" beat at the climax: place freeze with `freeze_after=1` at the climax frame.

For freezing a still frame as a producer (different mechanism), see the `hold` producer.

## Format conversion

### `imageconvert` — basic image format conversion

Internal format conversion (rgb/rgba/yuv422/yuv420 etc.). Mostly automatic; useful when forcing a specific intermediate format for compatibility.

### `sws_colortransform` — libswscale colorspace transform

The high-quality colorspace converter. Use for bt.601 ↔ bt.709 fixups when mixing legacy and modern footage.

### `swresample` — audio resample (avfilter)

Audio sample-rate conversion. Usually automatic via consumer settings.

## Deinterlacing

### `telecide` — telecine-aware deinterlace

For 24p→29.97i pulldown removal. Specialized; only relevant for telecined content.

For straightforward deinterlace, use the default xine deinterlacer (`mlt_service=deinterlace`) or `avfilter.yadif`.

## Auto-fade audio at clip edges

### `autofade`

Applies a short fade at the in/out of an audio clip to prevent clicks. Set-and-forget for casual audio cleanup.

## Greyscale conversion

### `greyscale` / `grayscale`

Both names work; `greyscale` is canonical (validator warns on `grayscale`). Converts color to luma-only.

Use as the base of stylization stacks or as input to a colorize step.

## Watermark (deprecated — don't use for new work)

### `watermark` (filter)

Older filter that overlays an image with optional alpha. The current best practice is:
- Watermark image on a separate track
- `qtblend` transition placing it at a corner

This gives more control over position, opacity, animation. The validator warns on `watermark`.

## FFT analysis

### `fft`

Computes the FFT of audio for advanced analysis filters. You won't reach for this directly unless writing a custom analysis pipeline.

## Specialty / niche

- `gpsgraphic` / `gpstext` — GPS-data overlays (action-cam workflow)
- `obscure` — pixelate region (privacy / anonymity)
- `pillar_echo` — broadcast pillar columns

## See also
- `transitions-deep.md` — `matte` for mask-based composition
- `text-overlays.md` — text producers + filters
- `audio-mastering.md` — proper audio cleanup pipeline
