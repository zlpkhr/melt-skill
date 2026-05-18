# Plugins — what's available and how to use it

This directory organizes the **428 filters**, **7 transitions**, and **28 producers** that MLT exposes (on this installation) by *job to be done*. Open the page that matches your editing goal, not the alphabetical filter list.

Run `melt -query filter=<name>` (or `producer=`, `transition=`) for the authoritative parameter list on the installed system. The scraped reference is at `../data/filters.json` etc.

## What's installed here

This documentation reflects a vanilla `brew install mlt` on macOS — your install may differ. To inventory:

```bash
melt -query filters     | wc -l    # filter count
melt -query producers   | wc -l
melt -query transitions | wc -l
melt -query consumers   | wc -l
```

Composition of the 428 filters on this install:
- **87** native MLT filters (`oldfilm`, `lift_gamma_gain`, `qtext`, `vidstab`, …)
- **~330** `avfilter.*` filters — the ffmpeg-filter bridge (covers most ffmpeg `-vf` / `-af` filters)
- **~15** `sox.*` audio filters — SoX library bridge
- **0** `frei0r.*` filters — frei0r module **not bundled with brew's mlt**; install separately (`brew install frei0r`, reinstall mlt with `--with-frei0r` if needed)
- **0** `ladspa.*` filters — LADSPA module not bundled; install separately if you want LADSPA audio plugins
- **0** `movit.*` — GPU/GLSL filters; require the movit module

If you install the optional modules, re-run `scripts/scrape_melt_docs.py` to refresh the JSON index.

## Pages by job-to-be-done

| Page | Use when |
|---|---|
| [color-grading.md](color-grading.md) | Tonal mapping, LUT, white balance, lift/gamma/gain, HSL tweaks, looks (Technicolor, sepia) |
| [stylization.md](stylization.md) | Vintage looks, oldfilm, vignette, drop shadow, glitch, ASCII / charcoal, dust/grain |
| [blur-keying-masks.md](blur-keying-masks.md) | Blur, stabilization, chroma key, luma key, rotoscoping, region masks |
| [text-overlays.md](text-overlays.md) | Titles, lower thirds, captions, dynamic text, typewriter, subtitle feeds |
| [audio-mastering.md](audio-mastering.md) | Levels, loudness normalization, EQ, compression, pitch shift, channel mapping |
| [transitions-deep.md](transitions-deep.md) | Beyond luma/qtblend basics — matte, affine, blend modes, layered transitions |
| [utilities.md](utilities.md) | Crop, freeze frame, telecine, autofade, watermark (deprecated), greyscale |
| [avfilter-bridge.md](avfilter-bridge.md) | How to call any ffmpeg filter via MLT's `avfilter.*` namespace |

## How to think about plugin choice

For most jobs you have three candidates:
1. **Native MLT filter** (`lift_gamma_gain`, `oldfilm`) — first-class, well-supported, animatable
2. **avfilter.\*** (the same filter under ffmpeg) — sometimes more featureful, sometimes slower, fewer animation hooks
3. **Optional module** (frei0r, movit) — when installed, often the most flexible/stylized

**Default to the native MLT filter** when one exists. Drop to `avfilter.*` when the native doesn't cover what you need. Reach for frei0r/movit only when stylization demands it and you've installed the module.

## Parameter conventions

Most filters share a small vocabulary:
- `in` / `out` — frame range the filter is active
- `disable` — `1` to keep the filter present but inactive (useful for A/B testing)
- Per-property `animation: yes` flag (in the scraped JSON) means the property accepts keyframe strings — see `../keyframes.md`
- Many native filters have a `mlt_image_format` property to control intermediate format

When in doubt, run:

```bash
melt -query filter=<name>
```

The output lists every parameter with type, range, default, and whether it's animatable.
