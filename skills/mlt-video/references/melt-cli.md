# melt CLI reference

`melt` is the command-line driver for the MLT framework. It can:
- Render an `.mlt` XML project: `melt project.mlt -consumer avformat:out.mp4 ...`
- Render a CLI-described composition: `melt clipA.mp4 clipB.mp4 -consumer ...`
- Serialize a CLI-described composition to XML: `melt clipA.mp4 ... -consumer xml:project.mlt`
- Introspect installed services: `melt -query filters` etc.
- Round-trip XML through the parser: `melt project.mlt -consumer xml:reformatted.mlt`

This skill prefers driving `melt` with an `.mlt` file you've authored. The CLI-flag form is a useful fallback for one-shots and a great way to generate XML skeletons.

## Synopsis

```
melt [options] [producer [name=value]]* +
```

`+` is a literal that terminates a `-group` block.

## Common flags

### Loading / output
| Flag | What it does |
|---|---|
| `-consumer id[:arg] [k=v]*` | Set output sink. Most important flag for rendering. |
| `-profile name` | Set processing profile (resolution + fps). |
| `-repository path` | Override the MLT modules directory. |
| `-serialise [file]` | Write the parsed command stream to a `.melt` file. |

### Logging / progress
| Flag | What it does |
|---|---|
| `-verbose` | Verbose logging |
| `-debug` | Debug logging |
| `-quiet` | Quiet logging |
| `-loglevel <level>` | Explicit level: `quiet`, `panic`, `fatal`, `error`, `warning`, `info`, `verbose`, `debug`, `timings` |
| `-progress` | Print progress lines |
| `-progress2` | Same but each on its own line (useful for parsing) |
| `-silent` | Suppress position/transport info |
| `-timings` | Show timing logs |

### Track building (only used in CLI form, not XML)
| Flag | What it does |
|---|---|
| `-track` | Add a new track |
| `-audio-track` / `-hide-video` | Audio-only track |
| `-video-track` / `-hide-audio` | Video-only track |
| `-null-track` / `-hide-track` | Hidden track |
| `-blank N` | Insert N blank frames on the current track |

### Filters & transitions (CLI form)
| Flag | What it does |
|---|---|
| `-filter name[:arg] [k=v]*` | Add a filter to the current track |
| `-attach name[:arg] [k=v]*` | Attach filter to last created service (e.g., last producer) |
| `-attach-cut name [k=v]*` | Attach to the most recent cut |
| `-attach-track name [k=v]*` | Attach to whole track |
| `-attach-clip name [k=v]*` | Attach to the producer |
| `-transition id[:arg] [k=v]*` | Add a transition between tracks |
| `-mix N` | Insert a mix transition of length N between the last two cuts |
| `-mixer name` | Type of transition to use for `-mix` |

### Cut operations
| Flag | What it does |
|---|---|
| `-join N` | Join N adjacent clips into one cut |
| `-remove` | Remove the most recent cut |
| `-repeat N` | Repeat the last cut N times |
| `-split frame` | Split the last cut at a relative frame |
| `-swap` | Swap the last two cuts |
| `-group [k=v]*` ... `+` | Apply k=v properties to all services until next `-group` or `+` |

### Chain-style producers (MLT 7+)
| Flag | What it does |
|---|---|
| `-chain id[:arg] [k=v]*` | Add a chain producer |
| `-link id[:arg] [k=v]*` | Add a link to the current chain |

### Introspection
| Flag | What it does |
|---|---|
| `-query` | List all registered services |
| `-query "producers"` | List producers |
| `-query producer=avformat` | Show parameters for the `avformat` producer |
| `-query "filters"` | List filters |
| `-query filter=volume` | Show params for `volume` |
| `-query "transitions"` | List transitions |
| `-query transition=luma` | Show params for `luma` |
| `-query "consumers"` | List consumers |
| `-query consumer=avformat` | Show params for avformat consumer |
| `-query "profiles"` | List installed profiles |
| `-query profile=atsc_1080p_30` | Show profile fields |
| `-query "presets"` | List encoder presets |
| `-query preset=h264-baseline` | Show specific preset |
| `-query "formats"` | List FFmpeg container formats |
| `-query "audio_codecs"` | List audio codecs |
| `-query "video_codecs"` | List video codecs |

`melt -query ...` is the canonical, authoritative reference for the services installed on the current system. Use it before guessing parameter names.

### Misc
| Flag | What it does |
|---|---|
| `-setlocale` | Locale-sensitive numbers (legacy) |
| `-help` | Help message |
| `-version` | Version + copyright |
| `-jack` | JACK transport sync |
| `-getc` | Use getc for keyboard input |

## Specifying producers and properties

A bare argument is interpreted as a producer:

```bash
melt clip.mp4
melt avformat:clip.mp4              # force the avformat producer
melt color:#1f1f1f out=29           # 30 frames of dark grey
melt pango:+title.txt out=89        # pango title from a file
```

Properties immediately after the producer apply to it:

```bash
melt clip.mp4 in=30 out=300 ratio=1.0
```

For an XML project, you typically only need:

```bash
melt project.mlt -consumer avformat:out.mp4 [k=v]*
```

## Consumer reference

The most important consumer is `avformat` (FFmpeg-backed file/stream output). Less common: `sdl2` (window playback), `xml` (serialize), `null` (discard).

### avformat — common parameters

| Param | Meaning |
|---|---|
| `target` | Output file path (alternative to `-consumer avformat:PATH`) |
| `vcodec` | Video codec (`libx264`, `libx265`, `prores_ks`, `h264_videotoolbox`, ...) |
| `acodec` | Audio codec (`aac`, `libmp3lame`, `libopus`, `libvorbis`, `pcm_s16le`) |
| `b` / `vb` | Bitrate / video bitrate (`5M`, `2500k`, ...) |
| `ab` | Audio bitrate (`192k`) |
| `crf` | Quality factor for x264/x265 (18=visually lossless, 23 default, 28 small) |
| `preset` | Encoder preset (`ultrafast` ... `veryslow`) |
| `tune` | x264/x265 tune (`film`, `animation`, `grain`, `stillimage`) |
| `pix_fmt` | `yuv420p` for compatibility, `yuv444p` for max quality |
| `f` | Container override (`mp4`, `mov`, `mkv`, `webm`) |
| `g` | GOP size (frames) |
| `r` | Output frame rate |
| `s` | Output resolution (`854x480`, `1920x1080`) |
| `threads` | Encoder threads |
| `movflags` | E.g., `+faststart` for web mp4 |

Run `melt -query consumer=avformat` for the full list on your system.

### sdl2 — playback (no file output)

```bash
melt project.mlt                          # default consumer is sdl2
melt project.mlt -consumer sdl2 progressive=1
```

### xml — serialize to XML

```bash
melt clip.mp4 -filter brightness level=1.1 -consumer xml:project.mlt
```

This is the cheap way to bootstrap an `.mlt` skeleton.

### null — discard output (testing)

```bash
melt project.mlt -consumer null
```

### multi — fan-out to multiple consumers

Used with `multi.<n>.<key>=<value>` indexing.

## Profile

Default is `dv_pal` if `MLT_PROFILE` and `-profile` are unset. Specify project profile via:

```bash
melt -profile atsc_1080p_30 project.mlt -consumer ...
```

Or inside the XML via a `<profile>` element, or on the `<mlt>` element with `profile=` attribute.

## In/out on the command line

You can render only a segment of the loaded timeline by passing `in=` and `out=` on the bare project:

```bash
melt project.mlt in=0 out=120 -consumer avformat:test.mp4 ...
```

This is the fastest way to bisect a render failure.

## Exit codes

`melt` returns 0 on success, non-zero on any error. The actionable diagnostic is on stderr. Always pipe stderr through `tee` or capture it when debugging:

```bash
melt project.mlt -consumer avformat:out.mp4 ... 2>&1 | tee melt.log
```

## Round-trip debugging

If you suspect MLT is parsing your XML differently than you intended, round-trip it:

```bash
melt project.mlt -consumer xml:parsed.mlt
diff project.mlt parsed.mlt
```

MLT will rewrite the XML in its canonical form. Differences are informative.
