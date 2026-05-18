# Blur, keying, and masks

Filters that selectively reveal, hide, blur, or stabilize parts of the image.

## Blur

### `box_blur` — fast box blur

The standard MLT blur. Parameters:
- `hradius` — horizontal blur radius in pixels (animatable)
- `vradius` — vertical blur radius
- `kernel` — number of iterations (more = closer to Gaussian, slower)

Animate to **30+ px radius** for a strong blur effect (intro reveal, motion blur, focus pull). Animate radius to 0 for a "rack focus" coming into clarity.

### `boxblur` (deprecated)

Older name; canonical is `box_blur`. The validator warns on the deprecated form.

### ffmpeg-bridged blurs

For more flexibility:
- `avfilter.gblur` — Gaussian blur with sigma control
- `avfilter.smartblur` — edge-aware blur (preserves details)
- `avfilter.boxblur` — ffmpeg's own box blur
- `avfilter.unsharp` — sharpen via unsharp mask (negative amount = blur)

## Stabilization

### `vidstab` — two-pass stabilization

The standard MLT video stabilizer (wraps libvidstab). Two-step process:
1. **First pass**: analyze motion (`mlt_service=vidstab` with `shakiness`, `accuracy`)
2. **Second pass**: apply transforms

For one-pass quick fix: `deshake` filter (lower quality, single-pass).

### `deshake`

Single-pass version. Quicker, less precise.

## Keying — pull a key from video

### `chroma` — chroma key

The green-screen tool. Parameters:
- `key` — color to key out (`#aarrggbb`)
- `variance` — color tolerance
- `softness` — edge feather

For best results: shoot against well-lit, non-reflective green/blue; key on `#00b140` (broadcast green) or `#0047ab` (broadcast blue) ± tolerance.

### `chroma_hold` — keep one color, desaturate the rest

The "Sin City" red rose effect. Specify which hue to keep; everything else becomes grayscale.

### `lumakey` — alpha from luminance

Generate an alpha channel based on luminance threshold. The dark areas become transparent (or vice versa with invert).

Use for: removing dark backgrounds, isolating bright elements, generating mattes from text.

### `threshold` — binary luma threshold

See `color-grading.md` — combined with `lumakey` to make stylized binary mattes.

## Masks

### `mask_start` + `mask_apply` — region-bounded filtering

Apply a filter only inside (or outside) a specified region:

1. **`mask_start`** — define the mask region (rect, shape, etc.) and the filter to apply
2. Place the filter(s) you want to mask
3. **`mask_apply`** — commit; everything between start and apply runs only inside the mask

Use for: blur faces in privacy mode, grade only a region (sky, face), localized stylization.

### `shape` — alpha-shape generator

Generates a soft-edged alpha shape (oval, rect). Use as input to `matte` transition for custom reveals or as the mask in `mask_start`/`mask_apply`.

## Rotoscoping

### `rotoscoping` — keyframed alpha curve

Hand-drawn rotoscoping support. Define vertex points per keyframe; MLT interpolates the alpha shape between keyframes.

For complex rotoscoping, do it in a dedicated tool (Glaxnimate, After Effects); pipe the resulting alpha into MLT via a producer.

## Spot remover

### `spot_remover` — paint over a region

Manual dust/wire-removal tool. Configure rectangular regions to remove and the filter inpaints from surrounding pixels. Use for dust spots, hot pixels, small wires.

## Recipes

### Privacy blur on faces
```
mask_start (rect tracking face position over time, animated)
  → box_blur (hradius=40, vradius=40)
mask_apply
```

### Focus pull (rack focus simulation)
```
box_blur with hradius/vradius keyframed: "0=20; 30=0"
```

### Background removal (lit green screen)
```
chroma key=#00b140 variance=0.18 softness=0.05
```

### Sin City selective color
```
chroma_hold (target=red) → desaturate rest
```

### Tracked text-shaped reveal
- Track A: the content
- Track B: white-on-black `qtext` producer with the reveal word
- `matte` transition a_track=A b_track=B

## See also
- `transitions-deep.md` — `matte` for using one track as alpha source
- `stylization.md` — `shape`, `vignette`, `obscure` for additional masking-style effects
- `color-grading.md` — `threshold` and `invert` as binary mask sources
- `../keyframes.md` — animating mask rects and blur radius
