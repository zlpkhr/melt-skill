# Stylization

Filters that go beyond grading — vintage looks, film artifacts, distortion, shape stylization. Reach for these when the look itself is the point.

## Vintage / film-emulation looks

### `oldfilm` — film aging artifacts

The single most useful stylization filter for "old film" looks. Compounds several artifacts:

| Parameter | Effect |
|---|---|
| `delta` | Strength of frame-position jitter (vertical shake) |
| `every` | Skip frames to simulate dropped frames |
| `brightnessdelta_up` / `brightnessdelta_down` | Random per-frame brightness fluctuation magnitude |
| `unevendevelop_up` / `unevendevelop_down` | Uneven development across the frame |
| `unevendevelop_duration` | Frames over which uneven development changes |
| `obscure` | Random dark spots (suspicion/decay) |

**Stack with**: `dust` (random spots), `lines` (scratchlines), `grain` for the full archival treatment.

### `dust` — random dirt particles

Drops semi-random dark/light specks on the image. Controllable density.

### `lines` (a.k.a. scratchlines) — vertical scratches

Random vertical lines simulating film scratches. Pair with `oldfilm`.

### `grain` — film grain

Adds plausible photographic grain. Should be the **last** stylization filter so the grain isn't smoothed.

### `sepia` — see `color-grading.md`

Single-tint monochrome look. Often the base layer of a vintage stack.

### `charcoal` — charcoal drawing effect

Edge-detection based, makes the image look hand-drawn. Stylized; use sparingly.

### `burningtv` / `BurningTV` — old CRT/TV burn effect

Flame-like distortion. Niche; useful for hacker-aesthetic / dream-sequence vibes.

## Distortion / surreal

### `mirror` — flip and overlay

Mirrors part of the image onto another. Parameters control axis (horizontal, vertical, X, Y) and percentage. Use for dream sequences, music videos, kaleidoscope effects.

### `wave` — sine-wave displacement

Distorts the image with a moving sine wave. Heat-mirage, underwater, hallucination.

### `dance` — temporal animation

Animates a transform over time, useful as a music-video stylization. Combine with audio-level for music-driven animation.

### `lightshow` — color cycling

Generates pulsing colored light bands. Music-video / strobe aesthetic.

### `choppy` — frame-dropping effect

Skips frames at intervals, producing a stop-motion-ish stutter. Two parameters: `frequency` (how often to drop) and `amount`.

### `strobe` — alpha strobing

Animates the image's alpha for strobing effects.

## Vignettes / borders

### `vignette` — corner darkening

The classic. Parameters: `smoothness`, `radius`, `x` / `y` (off-center vignette).

**Common pairing**: a subtle `vignette` (radius 0.7, smoothness 0.7) as the very last step of a grading pipeline focuses attention on the center.

### `dropshadow` — drop shadow

Adds a drop shadow under the image (only relevant when the image has alpha, e.g., a title overlaid). Configure offset, blur, color.

### `outline` — image outline

Edge-detected outline overlay. Stylization filter.

## Less-common stylization

### `shape` — alpha shape generator

Generates an alpha mask in a defined shape (oval, rectangle, etc.). Use as input to a transition or as a vignette alternative.

### `obscure` — region mosaic / pixelate

Pixelates a defined rectangular region. The privacy-blur tool.

### `pillar_echo` — vertical echo

Echoes the image vertically, simulating broadcast pillar columns. Niche.

### `cairoblend_mode` — set Cairo blend mode

Sets the blend mode (multiply, screen, overlay, etc.) for subsequent compositing via Cairo. Pair with multiple stacked tracks for blend-mode compositing without frei0r.

### `qtblend_mode` — set qtblend blend mode

Equivalent for qtblend-based pipelines.

## Stacking recipes

### "Vintage 8mm" look

```
sepia (or lift_gamma_gain warming) → oldfilm (medium settings) → dust → lines → vignette → grain
```

### "Music video chrome"

```
hslprimaries (push saturation) → mirror (vertical axis, low amount) → vignette → grain (subtle)
```

### "Surveillance footage"

```
greyscale → threshold (high) → grain (heavy) → vignette
```

### "Dream sequence"

```
brightness +0.3 → gamma 1.2 → vignette (smoothness 0.3) → wave (subtle) → grain
```

## Where to apply

- **Per clip**: filter inside `<entry>` — different clip, different look (uncommon for stylization)
- **Per track**: filter inside `<tractor track="N">` — a "B-roll has vintage look, A-roll is clean" approach
- **Project-wide**: filter inside `<tractor>` with no `track` — most common for stylization (the look is consistent)

## See also
- `color-grading.md` — primary tonal work before stylization
- `../keyframes.md` — animate stylization in/out (e.g., bleed into oldfilm over a transition)
- `../cookbook/techniques/montage-tonal.md` *(when written)* — mood-driven sequence editing
