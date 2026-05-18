# Source: https://www.mltframework.org/docs/profiles/

# MLT Profiles

## Overview

Profiles define output video properties. A profile is a text file loaded by name or absolute path.

## Profile Parameters

| Parameter | Purpose |
|-----------|---------|
| `description` | Human-readable label |
| `frame_rate_num` / `frame_rate_den` | Frame rate as a fraction |
| `width` | Width in pixels |
| `height` | Height in pixels |
| `progressive` | 0 = interlaced, 1 = progressive |
| `sample_aspect_num` / `sample_aspect_den` | Pixel aspect ratio |
| `display_aspect_num` / `display_aspect_den` | Display aspect ratio |
| `colorspace` | Color encoding (e.g., `601`, `709`) |
| `name` | Profile identifier |

`num/den` fractions avoid floating-point rounding errors.

## Standard Profiles

System profiles live in `$prefix/share/mlt/profiles`. Common ones:
- `dv_ntsc`, `dv_pal`
- `atsc_720p_50`, `atsc_1080p_25`, etc.
- Run `melt -query profiles` to list all installed.

## Loading Profiles

Priority order:
1. `MLT_PROFILE` env var (highest)
2. `MLT_NORMALISATION` (deprecated)
3. `MLT_PROFILES_PATH` env var (overrides system dir)
4. Hardcoded default (`dv_pal`)

Command-line:
```bash
melt -profile dv_ntsc some.dv
MLT_PROFILE=dv_ntsc melt some.dv
melt some.dv -consumer sdl2 mlt_profile=dv_ntsc
melt some.dv -consumer sdl2 mlt_profile=dv_ntsc progressive=1
MLT_PROFILE=./my_profile.txt melt some.dv
```

## Consumer Property Overrides

After loading a profile you can override individual parameters on the consumer:
- `fps`, `frame_rate_num`, `frame_rate_den`
- `width`, `height`, `progressive`
- `aspect_ratio`, `sample_aspect_num`, `sample_aspect_den`
- `display_ratio`, `display_aspect_num`, `display_aspect_den`
- `colorspace`

If you override aspect_num/den, also set aspect_ratio in floating point.

## Producer Initialization from Profile

Producers inherit:
- `fps`, `frame_rate_num`, `frame_rate_den`
- `aspect_ratio` (usually updated from file properties)

Frames inherit:
- `width`, `height`
- `aspect_ratio` (usually updated from file properties)

**Important:** Producers do not inherit individual parameters overridden on the consumer.

## Custom Profile Example

```
description=Custom Profile
frame_rate_num=24
frame_rate_den=1
width=1920
height=1080
progressive=1
sample_aspect_num=1
sample_aspect_den=1
display_aspect_num=16
display_aspect_den=9
colorspace=601
name=custom_1080p_24
```
