# Text overlays — titles, lower thirds, captions

MLT has multiple text engines. Pick by purpose.

## The engines

### `qtext` (producer + filter) — RECOMMENDED for new work

Qt-based text rendering. Modern, fast, with the right balance of features for most title work.

Available both as a **producer** (text as a clip) and as a **filter** (text overlaid on a producer/track).

Key properties (same on both):

| Property | Purpose |
|---|---|
| `text` | The text. Literal `\n` for line breaks. |
| `family` | Font family. `fc-list` to see what fontconfig knows. |
| `size` | Point size |
| `style` | `normal`, `italic`, `oblique` |
| `weight` | 100..900 (700 = bold, 900 = black) |
| `fgcolour` | `#aarrggbb` |
| `bgcolour` | `#aarrggbb` (use `00` alpha for transparent) |
| `olcolour` | Outline color |
| `outline` | Outline thickness in px |
| `pad` | Padding around text |
| `halign` | `left`, `center`, `right` |
| `valign` | `top`, `middle`, `bottom` |
| `geometry` | Bounding rect `X%/Y%:W%xH%[:opacity]` — animatable |

Producer-only properties:
- `length` — total frames (required; synthetic producer)

### `pango` (producer + filter) — older

Pango / Freetype-based text. Still works; on MLT 7+ prefer `qtext` for new authoring.

Distinguishing features:
- Supports **Pango markup** via `markup` property — `<b>`, `<i>`, `<span>` color/font tags inline
- Supports `+file.txt` syntax in `resource` to load text from file

Use Pango when you specifically need inline markup (mixed colors per word, etc.) or when copying from older Kdenlive projects.

### `text` (filter only) — basic text overlay

Lower-level than `qtext`. Less flexible; rarely needed.

### `dynamictext` (filter) — for runtime-evaluated text

`argument` accepts format strings:
- `#timecode#` — current timecode
- `#frame#` — current frame number
- `#smpte_df#` — SMPTE drop-frame timecode
- `#filename#` — current producer's resource
- `#hh:mm:ss#`, `#mm:ss#` — formatted time

Use for: timecode burn-ins for editorial review, frame counters for technical previews.

### `typewriter` (filter) — animated text reveal

Animates text appearing character-by-character. Properties:
- `typewriter` — `1` to enable
- `typewriter.cursor` — show cursor (0/1/2)
- `typewriter.cursor_blink_rate` — frames per blink
- `typewriter.cursor_char` — character to use as cursor
- `typewriter.step_length` — frames per character
- `typewriter.step_sigma` — random variation in step length
- `typewriter.macro_type` — preset (1 = standard typewriter)

Apply over a `qtext` producer/filter to get character-by-character reveal.

### `subtitle` / `subtitle_feed` (filter) — burned-in subtitles

Renders an SRT or live-feed subtitle stream into the video.

- `subtitle` — accepts an SRT file via `resource`
- `subtitle_feed` — accepts a live properties-file feed

For SRT burn-in: `mlt_service="subtitle" resource="/path/to/subs.srt"` and per-style properties for font/color/position.

## Specialty producers

### `kdenlivetitle` (producer) — Kdenlive title XML

Renders a Kdenlive title file. Use when you already have title XML from Kdenlive and want to re-render via melt. New work: prefer `qtext`.

### `gpstext` / `gpsgraphic` (filter) — GPS data overlay

Niche: overlays GPS/IMU data from a sidecar file. For action-cam / dashcam projects.

### `timer` (filter) — countup/countdown timer

Burns a running timer onto the video. Configurable format.

## Common patterns (point to primitives for full XML)

| Pattern | Primitive |
|---|---|
| Title card (standalone) | `../cookbook/primitives/07-title-card.md` |
| Lower third name banner | `../cookbook/primitives/08-lower-third.md` |
| Typewriter reveal | `../cookbook/primitives/29-typewriter.md` *(planned)* |
| End card / CTA | `../cookbook/primitives/30-end-card.md` *(planned)* |
| Burned subtitles from SRT | `../cookbook/primitives/09-burned-in-caption.md` *(planned)* |

## Best practices

- **Font availability**: only fonts visible via `fc-list` are usable. To bundle a custom font, install it into a known fontconfig path or set `FONTCONFIG_FILE`.
- **Bg color alpha**: `#00000000` (transparent) is essential when stacking text over video. `#000000ff` (opaque black) makes a card-style fill.
- **Animation**: `geometry` is the animatable rect. To slide a title in: `0=-100%/75%:100%x20%:100; 15=0/75%:100%x20%:100`.
- **Pad** is more reliable than baking padding into the text — it preserves the alignment computation.
- **Don't use the deprecated `watermark` filter** for text overlays. Use `qtext` + qtblend composition instead.

## See also
- `transitions-deep.md` — `qtblend` for compositing text producers over video
- `../keyframes.md` — animating geometry
- `stylization.md` — `dropshadow` filter to add a shadow under text
