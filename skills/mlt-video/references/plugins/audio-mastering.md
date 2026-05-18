# Audio mastering

The MLT toolbox for level, loudness, EQ, dynamics, and channel work. Order matters: typically **gain → channel mapping → EQ → dynamics → loudness normalize → limiter**.

## Levels & loudness

### `volume` — simple gain (most-used filter)

Linear gain control. `gain` 1.0 = unity, 0.5 = -6 dB, 2.0 = +6 dB. Supports `start`/`end` for linear ramps and `level` for keyframe strings.

**The fade-in/out workhorse**: `gain=0 end=1.0` over the in..out range = linear fade-in.

### `loudness` — EBU R128 loudness normalize

Single-pass loudness target. Parameters:
- `program` — target LUFS (broadcast: -23, streaming: -16, podcast: -14)

For most modern social/streaming work, target **-14 LUFS** (Spotify, Apple Music, YouTube guideline).

### `dynamic_loudness` — multi-pass loudness with window

Smarter than `loudness` for tracks with widely varying levels (e.g., voiceover + music sections). Computes a sliding-window analysis.

### `loudness_meter` — measurement (not adjustment)

Inserts metering without changing the audio. Use during development to verify loudness target was hit.

### `audiolevel` — audio peak / RMS metering

Computes per-frame audio levels and exposes them as properties. Useful upstream for level-based animation (e.g., text grows on loud frames).

### `audiolevelgraph` — visualize levels

Generates a visual level graph in the video. For preview/development.

### `audiowaveform` — render waveform overlay

Burn a waveform visualization into the video. Useful for podcast videos and music-video lyric reveals.

### `autofade` — auto-fade audio at clip edges

Applies short fades at the start/end of an entry's audio to prevent clicks. Subtle and forgiving.

## Channel work

### `audiochannels` — change channel count

Up-mix mono→stereo, down-mix surround→stereo. Set `channels` to target.

### `audiomap` — remap channels

Manual channel mapping: send input channel N to output channel M. Use when source has channels in the wrong order.

### `channelcopy` — duplicate one channel to others

Send one channel to multiple outputs (e.g., copy mic-on-channel-1 to both stereo outputs).

### `channelswap` — swap two channels

The "L/R reversed" fixer.

### `mono` — mixdown to mono

Reduces multi-channel to single channel.

### `panner` — pan left↔right

Audio pan filter. `start`/`end`/`level` support keyframes for left-to-right movement.

## EQ, dynamics, effects via SoX

The `sox.*` filter family wraps the SoX audio library and provides ~15 filters. Common ones:

| Filter | What it does |
|---|---|
| `sox.allpass` / `sox.band` / `sox.bandpass` / `sox.bandreject` | Filtering |
| `sox.bass` / `sox.treble` | Shelving EQ for low/high frequencies |
| `sox.bend` | Pitch bend |
| `sox.biquad` | Generic biquad filter (you supply coefficients) |
| `sox.chorus` | Chorus effect |
| `sox.compand` | Compander (compression + expansion) |
| `sox.contrast` | Loudness enhancement via contrast |
| `sox.dcshift` | Remove DC offset |
| `sox.deemph` | RIAA de-emphasis (analog/vinyl restoration) |
| `sox.delay` | Delay |
| `sox.dither` | Add dither for bit-depth reduction |
| `sox.echo` / `sox.echos` | Echo / multi-tap echo |
| `sox.equalizer` | Peaking EQ |
| `sox.fade` | Fade with non-linear curves (linear, log, quarter sine, half sine) |
| `sox.firfit` / `sox.fir` | FIR filter |
| `sox.flanger` | Flanger |
| `sox.gain` | Gain (SoX-specific, different model from `volume`) |

Run `melt -query filter=sox.<name>` for parameters.

## Pitch & time without speed change

### `rbpitch` — Rubber Band pitch shift

Shift pitch without changing duration. Parameters:
- `pitchscale` — multiplier (2.0 = up one octave, 0.5 = down one octave)
- `stretch` — `1` stretches duration without pitch change (timewarp-style)

Use to correct a slightly-off-pitch voiceover, or to stylize.

For full speed-with-pitch-preservation see `../cookbook/primitives/22-speed-ramp.md` (timewarp + rubberband).

## ffmpeg-bridged audio (avfilter.*)

When SoX or native MLT doesn't cover what you need:

| Filter | What it does |
|---|---|
| `avfilter.acompressor` | Dynamic range compressor |
| `avfilter.aecho` | Echo |
| `avfilter.afade` | Audio fade with multiple curve types |
| `avfilter.agate` | Noise gate (silence below threshold) |
| `avfilter.aphaser` / `avfilter.atremolo` | Modulation effects |
| `avfilter.alimiter` / `avfilter.dynaudnorm` | Limiter, dynamic normalize |
| `avfilter.aresample` | Sample-rate conversion |
| `avfilter.deesser` | De-esser (sibilance reduction) |
| `avfilter.equalizer` | Parametric EQ |
| `avfilter.highpass` / `avfilter.lowpass` | Shelving filters |
| `avfilter.loudnorm` | EBU R128 loudness normalize (alternative to native `loudness`) |
| `avfilter.silenceremove` | Auto-strip silences (clean up VO) |
| `avfilter.speechnorm` | Speech-aware loudness normalize |

ffmpeg parameters are prefixed `av.` in MLT properties.

## Pipeline by use case

### Spoken-word / podcast / vlog VO
1. `sox.compand` — gentle compression (4:1 above -18 dB)
2. `avfilter.deesser` — tame sibilants
3. `sox.equalizer` 80 Hz cut + 3 kHz lift — clarity
4. `loudness` or `avfilter.loudnorm` — to -14 LUFS
5. `autofade` — clean clip edges

### Music-bed mix
1. `volume` — duck to ~30% under VO
2. (track-level mix transition for layering — see [transitions-deep.md](transitions-deep.md))

### Live-recording cleanup
1. `avfilter.silenceremove` — strip dead air
2. `avfilter.afftdn` — fft denoise (room noise)
3. `dynamic_loudness` — varying-loudness normalize
4. `avfilter.alimiter` — true-peak limit

## See also
- `transitions-deep.md` — `mix` transition for cross-track audio
- `../keyframes.md` — animating volume / pan
- `../cookbook/primitives/10-music-bed.md` — music under video
- `../cookbook/primitives/11-fade-audio.md` *(planned)* — volume keyframes
