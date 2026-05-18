# mlt-video

A Claude skill for declarative video editing: author MLT XML, validate it, render with `melt`.

## What this skill does

Given clips and an intent, Claude (with this skill loaded) will:

1. Plan the edit (clip order, in/out, tracks, transitions, audio).
2. Write a declarative `.mlt` XML file.
3. Validate the XML against the bundled DTD and run semantic checks.
4. Render to mp4 (or any codec/container melt supports) via the `melt` CLI.
5. Debug failures by reading melt's stderr and consulting the bundled error handbook.

The skill knows ~30 primitive recipes (cuts, fades, titles, music beds, …), ~12 cinematic editing techniques (match cut, smash cut, J/L cuts, cross-cutting, montage methods, beat editing, …), and ~7 complete-format archetypes (YouTube long-form, Shorts/Reels, music video, trailer, vlog, slideshow, …).

## Prerequisites

- `melt` (from the [MLT framework](https://www.mltframework.org/)) — the renderer
- `ffmpeg` / `ffprobe` — for clip probing (optional but recommended)
- `xmllint` (from libxml2) — for DTD validation (optional, validator falls back gracefully)

The skill's SKILL.md includes per-platform install commands. Quick start:

```bash
# macOS
brew install mlt ffmpeg libxml2

# Debian/Ubuntu
sudo apt install -y melt libmlt-data ffmpeg libxml2-utils

# Verify
melt --version
```

Or run the bundled installer (macOS / Linux):

```bash
bash install.sh
```

## Installing the skill

### As a Claude Code skill

Copy the `mlt-video/` directory into one of:
- `~/.claude/skills/` (user-level, always loaded)
- `<project>/.claude/skills/` (project-level)

Then start a new Claude Code session. The skill will appear in `/skills`.

### As a `.skill` bundle

If you have a `.skill` file:

```bash
# From Claude Code:
/skill load mlt-video.skill
```

Or via the Anthropic skill-creator's package tool:

```bash
python -m scripts.package_skill <path-to-mlt-video>
```

This produces `mlt-video.skill` in the current directory.

### As a standalone package

The directory is self-contained. No network access is needed at runtime once `melt` is installed locally. You can also vendor it into any agent framework that supports markdown-frontmatter skills (Anthropic SDK custom skills, Claude Agent SDK, etc.).

## Layout

```
mlt-video/
├── SKILL.md                            # entry point: workflow + decision rules
├── README.md                           # this file
├── install.sh                          # bundled installer for melt + ffmpeg + xmllint
├── assets/
│   └── mlt-xml.dtd                     # bundled MLT XML DTD v7.0.0 (patched for xmllint)
├── scripts/
│   ├── validate_mlt.py                 # DTD + semantic validation
│   ├── render_proxy.sh                 # fast 480p H.264 proxy render
│   ├── render.sh                       # final 1080p H.264 + AAC render with sensible defaults
│   ├── probe_clip.sh                   # ffprobe wrapper → duration/fps/frames/size
│   ├── bpm_to_frames.py                # beat-grid generator for beat-synced edits
│   └── scrape_melt_docs.py             # regenerates references/data/*.json from local melt
└── references/
    ├── xml-grammar.md                  # every MLT XML element and attribute, with examples
    ├── melt-cli.md                     # CLI flag reference and consumer parameters
    ├── keyframes.md                    # animated property grammar (rects, opacity, gain, …)
    ├── profiles.md                     # project profiles (resolution, fps, aspect)
    ├── frame-arithmetic.md             # frames ↔ seconds, in/out conventions
    ├── track-model.md                  # tracks, multitracks, z-order, transitions
    ├── properties-cheatsheet.md        # most-used properties per service
    ├── validation.md                   # what the validator checks (and doesn't)
    ├── error-handbook.md               # melt errors → causes → fixes
    ├── data/                           # machine-readable docs scraped from local melt
    │   ├── producers.json              # 28 producers with parameters
    │   ├── filters.json                # 428 filters with parameters
    │   ├── transitions.json            # 7 transitions with parameters
    │   ├── consumers.json              # 11 consumers with parameters
    │   ├── profiles.json               # 76 built-in profiles
    │   └── links.json                  # 283 chain links
    ├── cookbook/
    │   ├── primitives/                 # atomic XML recipes (10+ entries)
    │   ├── techniques/                 # editing concepts (10+ entries)
    │   └── formats/                    # complete output archetypes (7+ entries)
    └── examples/                       # golden .mlt files + tiny test assets
        ├── 04-crossfade.mlt
        └── _assets/                    # synthetic blue_3s.mp4 + red_3s.mp4 test clips
```

## Distributing this skill

Three formats supported:

### 1. Directory (simplest)
Just zip and share the `mlt-video/` directory. Recipient extracts to their `~/.claude/skills/` or to a project's `.claude/skills/`.

### 2. `.skill` bundle (Anthropic-native)
Run skill-creator's packaging script:

```bash
python -m scripts.package_skill /path/to/mlt-video
```

Produces a single `mlt-video.skill` file (zip archive with marker). Load via Claude Code's `/skill load` or via the Skill Creator UI.

### 3. Tarball / git repo
The directory has no external dependencies beyond `melt` and `ffmpeg` (which the skill itself helps install). A `git clone` plus a symlink into `~/.claude/skills/` is a fine workflow.

## Quick smoke test

After installing the skill and `melt`:

```bash
cd mlt-video/references/examples
melt 04-crossfade.mlt -consumer avformat:/tmp/test.mp4 vcodec=libx264 crf=23 acodec=aac
open /tmp/test.mp4
```

You should see a 5-second video that fades between a blue field and a red field.

## License

The skill's contents (SKILL.md, references, scripts) are MIT-licensed. The bundled `assets/mlt-xml.dtd` is GPL-3.0 (from the MLT framework project) with a one-line patch noted inline.

## Credits

- [MLT Framework](https://www.mltframework.org/) — the engine this skill drives
- [Kdenlive](https://kdenlive.org/) and [Shotcut](https://shotcut.org/) — GUI editors that pioneered MLT XML idioms
- Eisenstein, Murch, and decades of editing craft — the conceptual vocabulary in `cookbook/techniques/`
