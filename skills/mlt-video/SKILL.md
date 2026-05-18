---
name: mlt-video
description: Use whenever the user wants to produce, edit, render, or assemble a video programmatically — montages, highlight reels, trailers, vlogs, explainers, YouTube/TikTok/Reels/Shorts, music videos, slideshows, time-lapses, ads, talking-head edits, B-roll cutdowns, interviews, or any edit combining clips with cuts, fades, dissolves, wipes, titles, lower thirds, music beds, voiceover, color grading, slow motion, Ken Burns, picture-in-picture, watermarks, beat-synced cuts, or techniques like match cuts, smash cuts, jump cuts, J/L-cuts, cross-cutting, or montage. Also when the user wants to render an existing .mlt file, debug melt errors, batch-produce variants, or reformat aspect ratios. Trigger on "edit this," "stitch clips," "make a video," "render," "crossfade," "add title," "burn captions," "make a short," "cut on the beat," "fix this .mlt" — even if melt or MLT isn't named. Produces declarative MLT XML and renders via the melt CLI; includes install help.
---

# mlt-video: declarative video editing with MLT XML + `melt`

## What this skill does

Given media and intent, you will:

1. **Verify melt is installed** (and install it if not). See [Installation](#installation).
2. **Understand the user's edit** — clips, goal, output format, constraints.
3. **Plan the edit** — clip order, in/out, tracks, transitions, overlays, audio.
4. **Pick a recipe** from the cookbook — primitives, techniques, or full-format archetypes.
5. **Write a `.mlt` XML file** that describes the composition declaratively.
6. **Validate** the XML against the DTD and run semantic checks.
7. **Render** with `melt`, starting with a fast low-res proxy.
8. **Debug** failures by reading `melt`'s stderr and consulting the error handbook.

You are not using a GUI editor. You are not opening Kdenlive. You are authoring MLT XML directly and rendering with the `melt` binary. The XML is portable, diff-able, and re-renderable at any quality/resolution.

## What is melt (and why not Kdenlive)?

The relationship:
- **MLT framework** (`libmlt`) — the underlying multimedia engine: producers, filters, transitions, consumers
- **`melt`** — the CLI binary that drives MLT
- **Kdenlive / Shotcut** — GUI editors that sit on top of MLT, persisting their projects as MLT XML

**We do not need Kdenlive or any GUI.** `melt` alone can render any valid MLT XML to video. Kdenlive's `.kdenlive` project files are MLT XML with a few `kdenlive:`-namespaced extensions that pure `melt` ignores.

---

## Installation

If `melt --version` works, skip ahead. Otherwise install it for the user's platform.

### macOS

```bash
brew install mlt
```

This pulls in ffmpeg, qt, frei0r, vid.stab, sox, opencv, ladspa, rubberband — roughly 20 dependencies and 5–10 minutes of build/download time. After install:

```bash
melt --version    # should print something like "melt 7.x.x"
```

If `brew` isn't installed, point the user to https://brew.sh first.

### Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install -y melt libmlt-data
```

For other distros:
- Fedora: `sudo dnf install mlt mlt-freeworld`
- Arch: `sudo pacman -S mlt`
- Nix: `nix-shell -p mlt`

### Windows

The simplest path is to install **Shotcut** from https://shotcut.org — it bundles `melt.exe` in `C:\Program Files\Shotcut\`. Add that path to `%PATH%` or call `melt.exe` directly. Alternatively, MSYS2: `pacman -S mingw-w64-x86_64-mlt`.

### From source (any platform)

```bash
git clone --depth 1 https://github.com/mltframework/mlt.git
cd mlt && cmake -B build && cmake --build build -j && sudo cmake --install build
```

Source build needs Qt, ffmpeg, frei0r, vid.stab dev packages. Only do this if package managers don't have a recent enough version.

### Optional but useful tools

```bash
# macOS
brew install ffmpeg libxml2 imagemagick      # ffprobe, xmllint, image tools

# Linux
sudo apt install ffmpeg libxml2-utils imagemagick
```

- `ffprobe` (from ffmpeg) — to probe input clip duration/fps/etc. The bundled `scripts/probe_clip.sh` requires it.
- `xmllint` (from libxml2) — DTD validation. The bundled `scripts/validate_mlt.py` calls it.

### Verifying the install

```bash
melt --version                                                           # version string
melt -query profiles 2>&1 | head -5                                      # should list atsc_*
melt -query filters 2>&1 | wc -l                                         # should be >100
melt color:#202020 out=29 -consumer avformat:/tmp/test.mp4 vcodec=libx264 # tiny render smoke test
ls -la /tmp/test.mp4 && rm /tmp/test.mp4
```

If `melt -query filters` returns only a handful of filters, the install is missing modules (frei0r, qt, etc.). Reinstall with the full dependency set.

---

## Why MLT XML rather than the melt CLI's `-filter`/`-transition` flags

The melt CLI accepts edits two ways:
- **CLI form**: `melt clipA.mp4 clipB.mp4 -transition luma in=20 out=40 a_track=0 b_track=1 -consumer ...`
- **Declarative XML**: `melt project.mlt -consumer ...`

**Always prefer the XML form** for anything beyond a single trivial cut. The XML is reviewable, diff-able, portable, and lets you validate before invoking `melt`. CLI form is a useful one-shot or a way to *generate* an XML skeleton via `-consumer xml:project.mlt`.

---

## Workflow

### 1. Understand the input

For every clip the user mentions, get absolute path + duration + fps. If unknown:

```bash
scripts/probe_clip.sh /abs/path/to/clip.mp4
```

Returns: `path, duration_seconds, fps, frames, width, height, has_audio`.

Then clarify (or infer with sensible defaults) the **output** the user wants:
- **Resolution & fps**: 1080p30 by default. 4K if all inputs are 4K and target permits. 9:16 vertical for "TikTok/Reels/Shorts."
- **Container & codecs**: mp4 + H.264/AAC by default. ProRes mov for editing handoff. WebM for web with no Apple support.
- **Duration**: bounded for shorts (≤60s), open for long-form.
- **Style/intent**: tutorial pace? music-video pace? cinematic dissolves? jump-cut vlog?

Ask the user only if you can't infer; otherwise commit to defaults and tell them what you picked.

### 2. Plan the edit

Sketch the timeline in your head or notes. Identify:
- Track count (one video track is fine for hard cuts; two for transitions; +1 for overlays; +1 for music)
- Per-track contents (clip order, in/out, gaps)
- Transitions (which kind, where, between which tracks)
- Audio plan (source audio kept? music bed? voiceover? fades?)
- Overlays (titles, lower thirds, watermark, captions)

Frame arithmetic is unforgiving. Compute frames at the project fps. Remember `in`/`out` are inclusive: 30 frames = `in=0 out=29` at 30 fps.

### 3. Pick a recipe

The cookbook has **four tiers** — read upward from the goal: pick a format → consult techniques → reach for recipes → adapt primitives.

**`references/cookbook/formats/`** — complete output archetypes (start here when the user names an output type: "YouTube video," "music video," "trailer")
- `youtube-longform.md` · `youtube-shorts.md` · `music-video.md` · `trailer.md` · `vlog.md` · `slideshow-video.md`
- Each format composes recipes + primitives into a working pipeline.

**`references/cookbook/techniques/`** — **concept-only** editing craft (no XML). Read these for *why* and *when*, not *how*. See `cookbook/techniques/_index.md` for the master index.
- Organized by source: `murch/` (Rule of Six, blink theory, emotion-first), `dmytryk/` (seven rules), `reisz/` (180°, 30°, eyeline match, match on action), `eisenstein/` (five montage methods + vertical montage), `thompson/` (six factors of every cut, motivation, sound), `katz_osteen/` (coverage, dialogue editing, invisible cut), `modern/` (hook editing, B-roll cadence, pattern interrupt, Tony Zhou's analyses).
- Plus standalone: `smash-cut.md`, `jump-cut.md`, `cross-cutting.md`, `beat-edit.md`, `talking-head-with-broll.md`, `whip-pan-transition.md`, `passage-of-time.md`.
- ~75 entries total. Each cites the canonical source.

**`references/cookbook/recipes/`** — **multi-step compositions** (XML). Patterns that need multiple tracks, multiple effects, or careful timing.
- `split-edit.md` (J/L cuts) · `broll-cover.md` (A-roll + B-roll) · `beat-grid-cuts.md` (BPM-locked) · `smash-to-title.md` (smash cut + stinger) · `accelerating-cross-cut.md` · `whip-pan-blur.md` · `long-dissolve.md` · `audio-duck.md`

**`references/cookbook/primitives/`** — **single-mechanism XML** recipes. Atomic building blocks.
- 11 entries: single-clip, hard-cuts, crossfade, fade-from-to-black, title-card, lower-third, music-bed, picture-in-picture, ken-burns, speed-ramp, vertical-from-horizontal, intro-card-then-content.

**`references/plugins/`** — service-by-service reference for the 428 filters / 7 transitions / 28 producers MLT exposes.
- Organized by job: `color-grading.md`, `stylization.md`, `blur-keying-masks.md`, `text-overlays.md`, `audio-mastering.md`, `transitions-deep.md`, `utilities.md`, `avfilter-bridge.md`.

### How to navigate

For "make a music video":
- **Format** → `formats/music-video.md`
- **Techniques** → `techniques/modern/mtv_music_video_grammar.md`, `techniques/eisenstein/metric-montage.md`, `techniques/beat-edit.md`
- **Recipes** → `recipes/beat-grid-cuts.md`
- **Primitives** → `primitives/22-speed-ramp.md`
- **Plugins** → `plugins/color-grading.md` for per-section color treatment

For "clean up an interview":
- **Format** → `formats/youtube-longform.md` (or `interview-doc.md` *(planned)*)
- **Techniques** → `techniques/katz_osteen/dialogue-return-to-speaker.md`, `techniques/modern/b_roll_cadence.md`, `techniques/dmytryk/rule-2-cut-long-not-short.md`
- **Recipes** → `recipes/broll-cover.md`, `recipes/split-edit.md`
- **Primitives** → `primitives/08-lower-third.md`, `primitives/10-music-bed.md`
- **Plugins** → `plugins/audio-mastering.md` for VO cleanup

If a request doesn't map cleanly to a format, work the other way: pick the technique(s) that describe what kind of edit decision the user is making, look at their "see also" for recipes/primitives, and assemble bottom-up.

### 4. Write the XML

Open `references/xml-grammar.md` for the element/attribute reference. Open the chosen cookbook entry for the structure. Adapt clip ids, paths, frame counts, text content.

Be conservative: don't invent properties. If unsure whether a property exists on a service, run `melt -query filter=<name>` (or `producer=...`, `transition=...`) to confirm.

### 5. Validate

Run before invoking melt:

```bash
scripts/validate_mlt.py project.mlt
```

DTD checks catch structural mistakes; the semantic layer catches missing files, out-of-range in/out, invalid track indices, duplicate ids, malformed keyframe strings.

### 6. Render

Always proxy first for non-trivial edits:

```bash
scripts/render_proxy.sh project.mlt /tmp/proxy.mp4   # 480p, fast
```

Inspect. If correct, render full:

```bash
scripts/render.sh project.mlt out.mp4                 # 1080p H.264 + AAC
```

Or direct invocation:

```bash
melt project.mlt -consumer avformat:out.mp4 \
    vcodec=libx264 acodec=aac \
    crf=20 preset=medium pix_fmt=yuv420p movflags=+faststart \
    -progress
```

For segment-only debug renders: pass `in=`/`out=` on the project itself:

```bash
melt project.mlt in=0 out=120 -consumer avformat:debug.mp4 vcodec=libx264 crf=23
```

### 7. Debug

If `melt` exits non-zero, the actionable diagnostic is on stderr. Consult `references/error-handbook.md` for common error→cause→fix mappings. After fixing, re-validate, proxy, then full render.

Useful tactics:
- Add `-verbose` to surface module loading details
- Round-trip the XML through MLT: `melt project.mlt -consumer xml:parsed.mlt` and diff
- Bisect the timeline with `in=`/`out=` segment renders

---

## Decision defaults

When the user doesn't specify:

| Decision | Default | Override when |
|---|---|---|
| Profile | `atsc_1080p_30` (1920×1080, 30 fps, progressive) | Inputs are 24/25/60 fps, or target is cinema/broadcast/vertical |
| Aspect | 16:9 | "Vertical," "TikTok," "Shorts," "Reels" → 9:16 (1080×1920) |
| Video codec | `libx264`, `crf=20`, `preset=medium`, `pix_fmt=yuv420p` | User asks for ProRes, HEVC, hardware encoder |
| Audio codec | `aac` at 192 kb/s | User asks for AAC LC quality, ProRes audio, MP3 |
| Container | `mp4`, `movflags=+faststart` | `.mov` for editing handoff, `.mkv` for arbitrary, `.webm` for VP9/Opus |
| Hard cut vs dissolve | Hard cut | Smoother feel asked, or transitioning between locations/scenes |
| Title duration | 2 seconds | Match the music or the user's spec |
| Music bed level | -18 dB under speech | "Music forward" or "no speech" |

## Anti-patterns

- **Don't use `composite` transition.** It's deprecated in MLT 7. Use `qtblend` for compositing and `luma` for dissolves.
- **Don't put `in`/`out` on a basic `<producer>` if you'll also use it in an `<entry>`** — let the entry decide which range of the source to use.
- **Don't invent frame numbers.** Probe inputs first.
- **Don't skip validation.** The DTD is cheap; let it catch typos before melt does.
- **Don't render at full resolution first.** Proxy → inspect → full.
- **Don't mix CLI `-filter` flags with an XML project unless intentionally chaining** (XML → `-filter watermark` → final). One source of truth at a time.
- **Don't use `pango` for new work on MLT 7+.** Prefer `qtext` unless the user specifically wants Pango markup.

---

## Layout

```
mlt-video/
├── SKILL.md                            # this file
├── assets/
│   └── mlt-xml.dtd                     # bundled DTD (v7.0.0)
├── scripts/
│   ├── validate_mlt.py                 # DTD + semantic checks (run before melt)
│   ├── render_proxy.sh                 # 480p quick render
│   ├── render.sh                       # final 1080p H.264 + AAC
│   ├── probe_clip.sh                   # ffprobe wrapper
│   ├── scrape_melt_docs.py             # regenerates references/data/
│   └── bpm_to_frames.py                # for beat-synced editing
└── references/
    ├── xml-grammar.md                  # every element + attribute, with examples
    ├── melt-cli.md                     # CLI flags + consumer params
    ├── keyframes.md                    # animated property grammar
    ├── profiles.md                     # built-in + custom profiles
    ├── frame-arithmetic.md             # frames ↔ seconds, in/out conventions
    ├── track-model.md                  # tracks, multitracks, z-order, transitions
    ├── properties-cheatsheet.md        # most-used properties per service
    ├── validation.md                   # what the validator checks
    ├── error-handbook.md               # melt errors → causes → fixes
    ├── editing-glossary.md             # match cut, J/L cut, etc. defined
    ├── data/                           # machine-readable (generated)
    │   ├── producers.json
    │   ├── filters.json
    │   ├── transitions.json
    │   ├── consumers.json
    │   └── profiles.json
    ├── cookbook/
    │   ├── primitives/                 # atomic XML recipes
    │   ├── techniques/                 # editing concepts (match cut, montage, …)
    │   └── formats/                    # complete archetypes (YouTube long-form, …)
    └── examples/                       # golden .mlt files
        └── _assets/                    # tiny sample inputs
```

Read references on demand. The cookbook is usually all you need; reach for grammar/cheatsheet only when adapting an edge case.
