# Primitive: reformat 16:9 → 9:16 vertical

## When to use
- Producing TikTok/Reels/Shorts from horizontal source
- Cropping to portrait orientation for mobile-first delivery
- Generating both horizontal and vertical variants from the same edit

## Mental model

The project profile is portrait (1080×1920). The horizontal source is composited via `qtblend` with a `rect` that crops to the action and optionally adds a blurred-background fill.

Two common approaches:
1. **Crop to action**: zoom and pan to keep the subject in frame.
2. **Letterbox/pillarbox**: place the full horizontal clip in the middle, fill with blurred background.

## General formula (works for any source aspect)

Define:
- `Cw × Ch` — canvas (project profile) resolution
- `Sw × Sh` — source clip resolution
- `Sar = Sw / Sh` — source aspect ratio
- `Car = Cw / Ch` — canvas aspect ratio

### Fit-by-width, letterbox top/bottom (works when source is wider than canvas)

```
rect_w_pct = 100
rect_h_pct = (Sh / Sw) × (Cw / Ch) × 100  = 100 × Car / Sar
rect_y_pct = (100 − rect_h_pct) / 2
rect      = "0/{rect_y_pct}%:100%x{rect_h_pct}%"
```

Example: 1920×1080 source → 1080×1920 canvas. `Sar=16/9=1.78`, `Car=9/16=0.5625`. `rect_h_pct = 100 × 0.5625 / 1.78 ≈ 31.6%`. `rect_y_pct = (100−31.6)/2 ≈ 34.2%`. Rect: `0/34%:100%x32%`.

### Fit-by-height, crop sides (center-crop)

```
rect_h_pct = 100
rect_w_pct = (Sw / Sh) × (Ch / Cw) × 100  = 100 × Sar / Car
rect_x_pct = (100 − rect_w_pct) / 2       <-- negative; means crop
rect      = "{rect_x_pct}%/0:{rect_w_pct}%x100%"
```

Example: 1920×1080 → 1080×1920. `rect_w_pct ≈ 316%`, `rect_x_pct ≈ −108%`. Rect: `-108%/0:316%x100%`.

## Skeleton — center-crop

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="vertical_1080p30" width="1080" height="1920"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="9" display_aspect_den="16"
           colorspace="709"/>

  <producer id="src" mlt_service="avformat">
    <property name="resource">/abs/horizontal.mp4</property>
  </producer>
  <producer id="bg" mlt_service="color">
    <property name="resource">#000000</property>
    <property name="length">600</property>
  </producer>

  <playlist id="bg_track">
    <entry producer="bg" in="0" out="599"/>
  </playlist>
  <playlist id="fg_track">
    <entry producer="src" in="0" out="599"/>
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="bg_track"/>
      <track producer="fg_track"/>
    </multitrack>
    <!-- 1920x1080 source → 1080x1920 canvas, center-crop sides. Tune empirically. -->
    <transition mlt_service="qtblend" in="0" out="599" a_track="0" b_track="1">
      <property name="rect">-108%/0:316%x100%:100</property>
      <property name="distort">0</property>
    </transition>
  </tractor>
</mlt>
```

Confirm with proxy renders — sub-pixel rounding in the rect string can leave a 1–2px black border. Tune the rect values by ±1% until clean.

## Skeleton — letterbox with blurred background

The same source plays twice: once on a lower track with blur (background), once on a higher track at fit-by-width (center). Both pinned by `mlt_service="avformat"` for the same `resource`.

```xml
<producer id="src_bg" mlt_service="avformat">
  <property name="resource">/abs/horizontal.mp4</property>
</producer>
<producer id="src_fg" mlt_service="avformat">
  <property name="resource">/abs/horizontal.mp4</property>
</producer>

<playlist id="bg_track">
  <entry producer="src_bg" in="0" out="599">
    <filter mlt_service="box_blur">
      <property name="hradius">40</property>
      <property name="vradius">40</property>
    </filter>
  </entry>
</playlist>
<playlist id="fg_track">
  <entry producer="src_fg" in="0" out="599"/>
</playlist>

<tractor id="main">
  <multitrack>
    <track producer="bg_track"/>
    <track producer="fg_track"/>
  </multitrack>
  <!-- background: crop to fit canvas, scale up so it fills (blurred edges) -->
  <transition mlt_service="qtblend" in="0" out="-1" a_track="0" b_track="0">
    <property name="rect">-78%/0:256%x100%:100</property>
    <property name="distort">1</property>
  </transition>
  <!-- foreground: scale to fit width, center vertically -->
  <transition mlt_service="qtblend" in="0" out="-1" a_track="0" b_track="1">
    <property name="rect">0/22%:100%x56%:100</property>
    <property name="distort">0</property>
  </transition>
</tractor>
```

The foreground rect places the source at full canvas width (1080) at its natural aspect (1080 × 9/16 = 607px tall, which is ~31% of 1920), positioned vertically centered. Math: y_offset = (1920−607)/2/1920 ≈ 34% → tweak with proxies.

## Variations
- **Smart-crop with motion tracking**: out of scope here; pre-process with a tool like Autoflip or run an external tracker, then animate the `rect` X/Y per scene.
- **1:1 square instead of 9:16**: change profile to `width="1080" height="1080" display_aspect_num="1" display_aspect_den="1"` and adjust rect accordingly.

## Pitfalls
- Aspect math is fiddly. Iterate with proxy renders until the framing looks right.
- Some clips have important content at the horizontal edges (text, faces) — center-crop will hide it. Reframe scene-by-scene or use letterbox.
- Don't forget the audio is unchanged; only the visual frame is reformatted.

## See also
- `primitives/28-pillarbox-letterbox.md` (the simpler letterbox without blur)
- `formats/youtube-shorts.md`, `formats/tiktok-reels.md` (full archetypes that use this primitive)
