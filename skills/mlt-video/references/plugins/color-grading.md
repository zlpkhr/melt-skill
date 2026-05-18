# Color grading

The MLT toolbox for shaping the look of an image. Order matters when stacking: typically **white balance → tonal mapping (lift/gamma/gain) → saturation → look (sepia, Technicolor) → LUT**.

## Native MLT color filters

### `lift_gamma_gain` — three-way color correction (THE workhorse)

The classical colorist's tool. Three independent zones — shadows (lift), midtones (gamma), highlights (gain) — each with R/G/B knobs.

| Parameter | Range | Default | Effect |
|---|---|---|---|
| `lift_r`, `lift_g`, `lift_b` | -1.0..1.0 | 0.0 | Shifts shadows. Positive lifts, negative crushes. |
| `gamma_r`, `gamma_g`, `gamma_b` | 0..2 | 1.0 | Reshapes midtones via gamma. >1 brightens, <1 darkens. |
| `gain_r`, `gain_g`, `gain_b` | 0..2 | 1.0 | Multiplies highlights. >1 brightens whites, <1 pulls down. |

All nine parameters are animatable (`animation: yes`).

**When to reach for it:** any time you want fine-grained tonal control. Cooling shadows + warming highlights gives the classic "teal-and-orange" look.

**Pitfall:** going past ±0.3 on lift or 1.7 on gain produces clipped, "video-y" results. Stay subtle.

### `hslprimaries` — per-color hue/sat/lum shifts

Adjusts the six primary hues (red, yellow, green, cyan, blue, magenta) independently. Use for "make the sky bluer without touching skin tones."

### `hslrange` — range-restricted HSL adjustment

Like Photoshop's "Color Range" — select a hue range with feather, then adjust H/S/L. Standard for secondary color correction.

### `brightness` — single-knob exposure

`level` 0..2 (1.0 = no change). Animatable. Useful for ramps (fade-from-black via brightness keyframes instead of a luma transition over black).

### `gamma` — single-knob midtone control

Reshapes the response curve. Use to recover detail in either shadows (gamma > 1) or highlights (gamma < 1). Subtler than `brightness`.

### `sepia` — single-color tinted look

Maps luminance to a single hue. Default is the classical brown sepia tone; `u`/`v` adjust to other tints (cyanotype with negative u, blueprint with positive v, etc.).

### `tcolor` — Technicolor / two-strip look

Stylized look filter applying a Technicolor-style transformation. Few parameters; use as-is for a strong cinematic look.

### `gradientmap` — luminance-to-color ramp

Maps grayscale luminance to a 2-color gradient. Useful for moody monochrome looks and for the "color heat-map" effect.

### `rgblut` — 1D RGB lookup table

Apply a per-channel 1D LUT defined as a properties file. Cheaper than 3D LUT, useful for simple curves.

### `lumaliftgaingamma` — luminance-only three-way

Like `lift_gamma_gain` but operates on luminance only. Use when you want exposure control without touching color balance.

### `threshold` — binary luminance threshold

Crushes the image to pure black/white above/below a luminance threshold. Stylization tool, also useful as the source for a key (luma key into a transition).

### `invert` — image negative

Inverts all three channels. Stylization or for use as input to a transition.

## `avfilter.*` color filters (the ffmpeg bridge)

When native MLT doesn't cover what you need, ffmpeg's bigger color toolbox is one prefix away.

| Filter | What it does | Use when |
|---|---|---|
| `avfilter.lut3d` | Apply a 3D LUT file (.cube, .3dl) | You have a downloaded film-emulation LUT |
| `avfilter.lut1d` | 1D LUT | Cheaper than 3D, mostly for curves |
| `avfilter.curves` | Per-channel curve adjustment | You want a curves panel rather than three-way |
| `avfilter.colorbalance` | Lift/midtone/highlight color balance | Alternative to native `lift_gamma_gain` |
| `avfilter.colortemperature` | Kelvin-based white balance | Warming/cooling by a single temperature value |
| `avfilter.colorchannelmixer` | Mixes RGB channels | "Vintage tint" via channel mixing |
| `avfilter.colorize` | Re-tint a desaturated image | After greyscale, paint a single hue |
| `avfilter.colorlevels` | Per-channel input/output levels | Photoshop "Levels" equivalent |
| `avfilter.colormatrix` | Convert between colorspaces | Repairing bt.601 ↔ bt.709 confusion |
| `avfilter.eq` | Brightness/contrast/saturation/gamma | One-stop for casual tweaks |
| `avfilter.hsvhold`/`hsvkey` | HSV-based keying | Background removal by hue |
| `avfilter.maskedclamp`/`maskedmerge` | Mask-driven combination | Selective grading by mask |
| `avfilter.selectivecolor` | Photoshop-style selective color | Boost specific colors only |
| `avfilter.shuffleplanes` | Swap YUV/RGB planes | Lo-fi stylization |
| `avfilter.tonemap` / `tonemap_opencl` | HDR → SDR tonemap | HDR-source workflows |

To invoke from MLT XML: `mlt_service="avfilter.lut3d"` and set the ffmpeg parameter names via `<property name="av.file">/path/to/lut.cube</property>` (ffmpeg avfilter properties are prefixed with `av.` in MLT).

## Stacking order

Standard color pipeline order (apply in this sequence as filters on a producer or track):

1. **White balance** — `avfilter.colortemperature` or HSL primaries
2. **Tonal mapping** — `lift_gamma_gain` (the big lever)
3. **Saturation** — adjust via HSL primaries or `avfilter.eq`
4. **Look / LUT** — `avfilter.lut3d` for a film emulation, or `tcolor`/`sepia` for stylized
5. **Vignette** — `vignette` filter (see [stylization.md](stylization.md))
6. **Grain** — `grain` filter, very last so it isn't smoothed by upstream filters

## When to grade per-clip vs per-track vs project-wide

- **Per-clip** (filter inside `<entry>`): when one clip is over/underexposed relative to the cut
- **Per-track** (filter inside `<tractor>` with `track="N"`): consistent treatment across a track (B-roll color match)
- **Project-wide** (filter inside `<tractor>` with no `track`): final look applied to the whole render

Grade individual clips first, then apply a single project-wide look LUT — the same recipe used in DaVinci Resolve.

## See also
- `../keyframes.md` — animating color parameters across a clip (e.g., color shift over a transition)
- `../primitives/19-color-grade.md` *(planned)* — full XML example of a grade pipeline
- [stylization.md](stylization.md) — for filters that go beyond grading into look-design (oldfilm, vignette)
