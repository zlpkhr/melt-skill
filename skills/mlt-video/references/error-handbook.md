# Error handbook

Common `melt` errors, what they actually mean, and how to fix the XML.

The most useful single tactic: run with `-verbose` to see module loading and producer initialization. The second most useful: round-trip with `-consumer xml:parsed.mlt` and diff against your source — MLT may be parsing differently than you intend.

---

## Producer / resource errors

### `[producer_avformat] Failed to open '<path>'`
**Cause**: file doesn't exist, isn't readable, or has an unsupported codec.

**Fixes**:
1. Check the path is absolute and the file exists: `ls -la <path>`.
2. Verify the codec is supported: `ffprobe <path>`. If it's an exotic codec, transcode first to H.264.
3. If the path has spaces, ensure XML escaping is correct (no need to escape spaces, but `&`, `<`, `>` must be entity-escaped).

### `failed to load producer X`
**Cause**: MLT couldn't construct the producer plugin. Wrong `mlt_service`, or the plugin isn't installed.

**Fixes**:
1. `melt -query producers` — is the service name in the list?
2. For text producers, `pango` and `qtext` require the corresponding modules. If missing, reinstall MLT with full deps.

### Black/silent output, no error
**Cause**: producer loaded but isn't actually producing frames where you expect.

**Fixes**:
1. Check `<entry in=... out=...>`: out-of-range `out` clamps to clip end, but a bogus `in` can render zero frames.
2. Run `melt <project> -verbose` and look for "out of range" / "skipping" lines.
3. Confirm the producer has a `<property name="resource">` and the value is correct.

---

## Transition errors

### `transition: a_track == b_track`
**Cause**: both track indices the same.

**Fixes**: ensure `a_track` and `b_track` are different. Indices are 0-based and assigned by `<track>` order inside `<multitrack>`.

### Transition has no visible effect
**Cause**: `in`/`out` outside the timeline range; or one of the tracks is blank in the range; or wrong track indices.

**Fixes**:
1. Run `scripts/validate_mlt.py` — it catches some transition mis-wirings.
2. Both tracks must have content during `in..out`. If track B is `<blank>` there, the transition has nothing to mix.
3. Try toggling `reverse` if the apparent direction is wrong.

### `composite` transition not behaving like `qtblend`
**Cause**: `composite` is deprecated in MLT 7.

**Fix**: switch to `qtblend`. Property differences:
- `composite` → `geometry` strings
- `qtblend` → `rect` strings (same syntax, slightly different defaults)

---

## XML / DTD errors

### `validity error: ID X already defined`
**Cause**: two elements share the same `id` attribute.

**Fix**: rename one. Search the XML for duplicate `id="..."`.

### `validity error: element <X> not declared`
**Cause**: typo in element name, or you're using an MLT 6 element on MLT 7+ (e.g., `<group>` was renamed).

**Fix**: check against `references/xml-grammar.md`. The DTD is at `assets/mlt-xml.dtd`.

### `validity error: required attribute X missing`
**Cause**: typically `frame_rate_num` / `frame_rate_den` / `width` / `height` / `progressive` on `<profile>`, or `length` on `<blank>`.

**Fix**: add the missing attribute. See the DTD for required attributes per element.

### `Entity not defined`
**Cause**: using an XML entity (`&foo;`) without declaring it in a `<!DOCTYPE [ ... ]>`.

**Fix**: either avoid entities or declare them in a DOCTYPE preamble (rare — most projects don't need this).

---

## Consumer / encoder errors

### `[consumer_avformat] Could not find video codec: <name>`
**Cause**: FFmpeg build doesn't include that encoder.

**Fix**: `ffmpeg -encoders | grep <name>` to confirm what's available. Common fallbacks: `libx264`, `libx265`, `mpeg4`, `prores_ks`.

### `[consumer_avformat] Could not open video codec`
**Cause**: codec parameters incompatible (e.g., odd resolution for some codecs).

**Fix**:
1. Make sure width/height are even numbers (mandatory for x264 yuv420p).
2. Try simpler params first: `vcodec=libx264 crf=23`. Add complexity once that works.

### `Cannot allocate memory` / OOM kill
**Cause**: very high-res renders with many tracks/effects.

**Fix**:
1. Reduce concurrent tracks.
2. Use a `null` consumer to test the pipeline.
3. Render in segments via `in`/`out` on the project and stitch.

---

## Audio errors

### Audio click at every cut
**Cause**: hard cut across non-zero audio amplitude.

**Fix**:
1. Cut on silence boundaries when possible.
2. Add a 1-frame `mix` audio crossfade at the cut point.
3. Or apply an `audioseam` filter (smooths boundaries).

### No audio in output
**Cause**: 
- audio track has `hide="audio"` or producer has `audio_index="-1"`
- `mix` transition never engages (`always_active=0` and no overlap)
- consumer `acodec` is empty/unsupported

**Fix**:
1. Confirm `acodec=aac` (or similar) on the avformat consumer.
2. Check `hide`/`audio_index` settings on the relevant tracks.
3. For multi-track audio, use `mix` with `always_active="1"`.

### Music way too loud / way too quiet
**Cause**: `gain` on `volume` filter is on a linear scale, not dB.

**Fix**: 0.0 = silence, 1.0 = unity, 2.0 = +6 dB. Music beds usually want 0.2–0.4 under speech. Use `loudness` filter for EBU R128 normalization if you need dB-accurate output.

---

## XML structure errors

### `<filter>` not affecting anything
**Cause**: 
- the filter is outside any producer/playlist/tractor it should target
- `in`/`out` range is empty
- `track` attribute references a non-existent track

**Fix**:
1. Filters inside `<entry>` apply to that entry.
2. Filters inside a `<tractor>` with no `track` attribute apply to final output.
3. Filters inside a `<tractor>` with `track="N"` apply to track N.

### `<transition>` outside `<tractor>`
**Cause**: transitions only work inside a `<tractor>` (after the `<multitrack>`).

**Fix**: move the `<transition>` inside the `<tractor>`.

### Track order doesn't match expected z-order
**Cause**: track indices are by document order in `<multitrack>`. Higher index = on top.

**Fix**: reorder `<track>` elements.

---

## Performance issues

### Render is impossibly slow
**Cause**: large number of effects, high-res input, complex compositing, single-threaded codec.

**Fixes**:
1. Use proxy render first (`scripts/render_proxy.sh`).
2. Add `threads=N` on the consumer.
3. Pre-transcode inputs to a faster intermediate (ProRes, DNxHD).
4. Avoid `frei0r.*` filters when MLT-native equivalents exist (they're slower).
5. Hardware encoding on macOS: `vcodec=h264_videotoolbox`.

### Realtime preview chokes during playback
**Cause**: SDL2 consumer can't keep up with complex compositions.

**Fix**: render proxies, view as files instead of live preview.

---

## When all else fails

1. **Bisect the timeline**: `melt project.mlt in=0 out=120 -consumer ...`. Halve until you find the broken section.
2. **Strip filters/transitions** one at a time and re-render until it works.
3. **Round-trip the XML**: `melt project.mlt -consumer xml:parsed.mlt` and `diff` against the original. The diff shows how MLT interpreted your input.
4. **Run with `-debug`** for verbose internal logging.
5. **Check the GitHub demo files** (`research/mlt/demo/` in this repo) for a working example of the pattern you're trying to use.
