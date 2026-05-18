# The `avfilter.*` bridge — using ffmpeg filters from MLT

About **330 of the 428 filters** on a default MLT install are `avfilter.*` — ffmpeg filters exposed as first-class MLT services. This is the gateway to the entire ffmpeg ecosystem from inside MLT XML.

## How it works

MLT wraps each ffmpeg avfilter as a service named `avfilter.<ffmpeg_filter_name>`. The ffmpeg filter parameters are exposed as MLT properties **prefixed with `av.`**.

ffmpeg CLI:
```
ffmpeg -i in.mp4 -vf "eq=contrast=1.2:brightness=0.05:saturation=1.3" out.mp4
```

Equivalent MLT XML filter:
```xml
<filter mlt_service="avfilter.eq">
  <property name="av.contrast">1.2</property>
  <property name="av.brightness">0.05</property>
  <property name="av.saturation">1.3</property>
</filter>
```

## Discovering parameters

```bash
melt -query filter=avfilter.eq
```

…lists every parameter ffmpeg's `eq` accepts. You can also reference the ffmpeg docs (https://ffmpeg.org/ffmpeg-filters.html) — the parameter names are the same, just prefix with `av.`.

## When to reach for `avfilter.*`

1. **Native MLT doesn't have it.** Ffmpeg has hundreds of filters MLT doesn't natively offer:
   - `avfilter.unsharp` — sharpen (no native equivalent)
   - `avfilter.deshake` — alternative stabilizer
   - `avfilter.signalstats` — signal statistics analysis
   - `avfilter.zscale` — high-quality scaler with HDR support
   - `avfilter.tonemap` — HDR → SDR tonemap
   - `avfilter.afftdn` — FFT audio denoise
   - `avfilter.atempo` — audio time-stretch
   - `avfilter.aformat` — audio format conversion

2. **You want the ffmpeg-specific behavior.** When an ffmpeg filter has parameters or quality characteristics the MLT native version doesn't expose.

3. **You're porting an ffmpeg pipeline.** If you have a working `-filter_complex` string, translating each filter to `avfilter.*` is mechanical.

## When to prefer native MLT

1. **Animation support.** Native MLT filters tend to have first-class animation (`animation: yes` in the scraped JSON) for their parameters. `avfilter.*` parameters animate via keyframe expressions but the syntax is different.

2. **Service-tree integration.** Native filters interact better with MLT's track model, multitrack compositing, and frame caching.

3. **Performance.** Some `avfilter.*` filters re-encode internally; native filters work on MLT's image format directly.

## Cookbook of useful avfilters

### Video

| Filter | Use |
|---|---|
| `avfilter.unsharp` | Sharpen (negative amount = blur, useful for stylization) |
| `avfilter.gblur` | Gaussian blur with sigma |
| `avfilter.smartblur` | Edge-aware blur |
| `avfilter.atadenoise` | Adaptive denoise |
| `avfilter.hqdn3d` | High-quality 3D denoise |
| `avfilter.lut3d` | Apply .cube / .3dl LUT (industry standard) |
| `avfilter.curves` | Per-channel curves (Photoshop-style) |
| `avfilter.colorbalance` | Lift/midtone/highlight color balance |
| `avfilter.colortemperature` | Kelvin white balance |
| `avfilter.zscale` | Best-in-class scaler |
| `avfilter.tonemap` | HDR tonemap |
| `avfilter.tinterlace` | Field interlace |
| `avfilter.fieldorder` | Force field order |
| `avfilter.deflicker` | Frame-rate deflicker (timelapses) |
| `avfilter.minterpolate` | Motion interpolation (smooth 30→60) |
| `avfilter.tblend` | Temporal blend (motion blur fake) |
| `avfilter.eq` | One-stop brightness/contrast/sat/gamma |

### Audio

| Filter | Use |
|---|---|
| `avfilter.loudnorm` | EBU R128 normalize |
| `avfilter.dynaudnorm` | Dynamic-range normalize |
| `avfilter.alimiter` | True-peak limiter |
| `avfilter.acompressor` | Compressor |
| `avfilter.agate` | Noise gate |
| `avfilter.deesser` | De-esser |
| `avfilter.afftdn` | FFT denoise |
| `avfilter.speechnorm` | Speech-aware normalize |
| `avfilter.silenceremove` | Auto-strip silences |
| `avfilter.aresample` | Sample-rate convert |
| `avfilter.atempo` | Time-stretch (0.5..2.0) |
| `avfilter.equalizer` | Parametric EQ |
| `avfilter.highpass` / `avfilter.lowpass` | Shelving |
| `avfilter.aecho` | Echo |
| `avfilter.aphaser` | Phaser |

## Pitfalls

- **Param name confusion.** ffmpeg sometimes has multiple parameter aliases (`bright` vs `brightness`); MLT exposes the canonical one. Check `melt -query`.
- **Per-frame vs per-stream.** Some avfilters expect a full stream context (e.g., loudnorm's two-pass mode). Single-pass behavior in MLT may be sub-optimal for those filters; use native MLT `loudness` for single-pass.
- **Audio sample format.** ffmpeg often requires specific sample formats; usually MLT handles conversion, but for edge cases you may need an `avfilter.aformat` upstream.

## See also
- `color-grading.md` — pairs the avfilter color tools with native equivalents
- `audio-mastering.md` — same for audio
- `../melt-cli.md` — `melt -query filter=avfilter.<name>` for authoritative params
