# Transitions — deep dive

MLT has only **7 transitions** total (`qtblend`, `vqm`, `affine`, `composite`, `luma`, `mix`, `matte`), but they cover far more ground than the count suggests. This page goes beyond the surface use of luma/qtblend that you find in the primitive cookbook.

## Inventory

| Transition | Job |
|---|---|
| `luma` | Dissolve (no resource) or bitmap wipe (with greyscale .pgm) |
| `qtblend` | Modern composite — position, scale, opacity, blend mode |
| `affine` | Animated geometric composite — pre-dates qtblend, similar capability |
| `mix` | Audio crossfade / mix |
| `matte` | Use one track as alpha for another |
| `composite` | Deprecated — historic compositor; use qtblend |
| `vqm` | Video Quality Measurement — analysis only, not for rendering |

## Deep on each

### `luma` — dissolves and wipes

The single most useful transition for cuts that aren't hard cuts.

**As dissolve (no resource):**
```
mlt_service=luma a_track=0 b_track=1 in=N out=M
```

**As wipe (with greyscale bitmap):**
```
mlt_service=luma resource=/abs/wipe.pgm softness=0.2 invert=0 reverse=0
```

The bitmap's luminance defines the wipe: black areas reveal first, white areas reveal last. Curated luma bitmap collections at [mlt.sf.net](https://mlt.sf.net) — diagonal, clock, barn door, iris, etc.

Properties:
- `resource` — path to greyscale image (any size; rescales)
- `softness` — feather of the wipe edge (0..1)
- `invert` — flip the bitmap's black/white meaning
- `reverse` — reverse the wipe direction
- `progress` — manual progress override (animatable; use for non-linear wipes)
- `alpha_over` — composite-over rather than replace

### `qtblend` — modern compositing (use this, not `composite`)

The standard tool for "place this track at this rectangle on top of that track."

```
mlt_service=qtblend a_track=0 b_track=1 in=N out=M
rect="x%/y%:w%xh%:opacity"   <!-- animatable -->
distort=0       <!-- 0 = preserve aspect ratio, 1 = stretch -->
compositing=0   <!-- blend mode index; see below -->
rotation=0      <!-- degrees, animatable -->
```

**Blend mode indices** (the `compositing` property):
- 0 — Source Over (default, the standard "B over A")
- 1 — Source In
- 2 — Destination Over
- 3 — Destination In
- 4 — Source Out
- 5 — Destination Out
- 6 — Source Atop
- 7 — Destination Atop
- 8 — Xor
- 9 — Plus (additive)
- 10 — Multiply
- 11 — Screen
- 12 — Overlay
- 13 — Darken
- 14 — Lighten
- 15 — Color Dodge
- 16 — Color Burn
- 17 — Hard Light
- 18 — Soft Light
- 19 — Difference
- 20 — Exclusion

(Indices follow Qt's QPainter::CompositionMode enum.) For "Multiply" / "Screen" / "Overlay" Photoshop-style blends, you don't need frei0r — qtblend has them.

### `affine` — animated geometric composite

Predecessor to qtblend; many demos use it. `rect` is animatable; supports `fill`, `distort`, `halign`/`valign`, `luma`/`mix` for masked transitions.

Use `affine` when:
- You want the slightly different feel of its scaling algorithm
- You're adapting an older MLT example

Default to `qtblend` for new work.

### `mix` — audio crossfade / co-mixing

The only audio transition. Two modes:
- **Crossfade**: `start=0 end=1` over the in..out range — A fades out, B fades in
- **Co-mix** (mix together without crossfade): `always_active=1 combine=1` — both audio sources play simultaneously throughout

Common pitfall: forgetting `always_active=1` for a music bed running parallel to dialogue — without it the mix only engages over the transition's in..out and silence elsewhere.

### `matte` — alpha from another track

Track A becomes visible only where Track B is non-black. Use for:
- Custom-shape reveals (animated logo with hand-drawn mask)
- Selective grading (mask a region, grade only that region)
- Text-shaped reveal (qtext on track B as the matte)

### `composite` — DEPRECATED

The historical compositing transition. Still works but use `qtblend` for new work. The skill's validator emits a warning for any `composite` in your XML.

### `vqm` — quality measurement

Not a rendering transition; computes Video Quality Measurement metrics between two tracks (your render vs a reference). For QA/CI pipelines.

## Layered transitions

Multiple transitions over the same range are allowed and stack:

```xml
<tractor>
  <multitrack>
    <track producer="bg"/>
    <track producer="fg"/>
  </multitrack>
  <!-- Compose track 1 onto track 0 with qtblend -->
  <transition mlt_service="qtblend" in="0" out="-1" a_track="0" b_track="1">
    <property name="rect">10%/10%:80%x80%:100</property>
  </transition>
  <!-- ALSO crossfade audio between the two tracks -->
  <transition mlt_service="mix" in="0" out="-1" a_track="0" b_track="1">
    <property name="always_active">1</property>
    <property name="combine">1</property>
  </transition>
</tractor>
```

Visual layout (qtblend) and audio layout (mix) wired independently is the norm for any non-trivial composition.

## When to use which

| Goal | Transition |
|---|---|
| A→B dissolve | `luma` no resource |
| Wipe with a custom shape | `luma` with .pgm resource |
| Picture-in-picture / split-screen / inset | `qtblend` |
| Animated scale/position | `qtblend` with keyframed rect |
| Photoshop-style blend mode (multiply, screen…) | `qtblend` with `compositing=N` |
| Reveal one track through a shape on another | `matte` |
| Audio crossfade or co-mix | `mix` |
| QA against a reference render | `vqm` |

## See also
- `../keyframes.md` — animating `rect` and `progress`
- `../cookbook/primitives/04-crossfade.md` / `05-wipe.md`
- `../cookbook/primitives/13-picture-in-picture.md`
- `stylization.md` — `cairoblend_mode` / `qtblend_mode` filters for blend modes on filters
