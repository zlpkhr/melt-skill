# Recipe: beat-grid cuts (BPM-locked editing)

Implements `techniques/beat-edit.md`. Computes frame positions from BPM and project fps, then places clip cuts on the grid.

## The mechanic

A continuous music track on its own audio-only track (never interrupted) + a video track with `<entry>` boundaries that land on computed beat positions. All video-source audio is muted so only the music plays.

## Compute the frame grid

```
frames_per_beat = (60 / BPM) × fps
```

For 120 BPM at 30 fps: `0.5 × 30 = 15` frames per beat. For 128 BPM at 30 fps: ~14.06 frames; round to 14 and accept ≤1-frame drift over 16 bars.

Generate with `scripts/bpm_to_frames.py`:

```bash
scripts/bpm_to_frames.py --bpm 120 --fps 30 --bars 16
```

…prints the beat positions. Use those as the `out` of each entry (subtract 1 for inclusive endpoints).

## XML — 120 BPM at 30 fps, cut every beat (15 frames each)

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <!-- profile ... -->

  <producer id="music" mlt_service="avformat">
    <property name="resource">/abs/song.flac</property>
  </producer>
  <producer id="c1" mlt_service="avformat"><property name="resource">/abs/c1.mp4</property></producer>
  <producer id="c2" mlt_service="avformat"><property name="resource">/abs/c2.mp4</property></producer>
  <producer id="c3" mlt_service="avformat"><property name="resource">/abs/c3.mp4</property></producer>
  <producer id="c4" mlt_service="avformat"><property name="resource">/abs/c4.mp4</property></producer>

  <playlist id="track_video">
    <!-- Each entry = 15 frames = 1 beat -->
    <entry producer="c1" in="30"  out="44"/>
    <entry producer="c2" in="60"  out="74"/>
    <entry producer="c3" in="90"  out="104"/>
    <entry producer="c4" in="120" out="134"/>
    <entry producer="c1" in="200" out="214"/>
    <entry producer="c2" in="230" out="244"/>
    <!-- ... continue with computed frame positions ... -->
  </playlist>
  <playlist id="track_music" hide="video">
    <entry producer="music"/>      <!-- uninterrupted -->
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_video"/>
      <track producer="track_music"/>
    </multitrack>
    <!-- Mute video sources entirely -->
    <filter mlt_service="volume" track="0">
      <property name="gain">0</property>
    </filter>
  </tractor>
</mlt>
```

## Variations

### Cut every 2 beats (medium-pace verse feel)
Each entry is 30 frames instead of 15. `bpm_to_frames.py --per 2`.

### Cut every bar (slower establishing feel)
60 frames per entry (at 120 BPM, 4/4). `--per 4`.

### Tempo variation per section
- Verse: cut every 2 bars (120 frames)
- Pre-chorus: every bar (60 frames)
- Chorus: every beat (15 frames)
- Drop: every half-beat (7-8 frames) for 4-8 bars
- Final chorus / outro: back to bar-pace, ramp down

Generate frame positions per section and concatenate the `<entry>` lists.

### Fractional BPM (non-metronomic music)
Songs that aren't strictly metronomic (live recordings, swung tracks) require beat positions computed per-beat rather than `N × frames_per_beat`. Use a beat-detection tool (Aubio CLI, librosa, or a DAW) to dump exact beat times, then convert each to a frame.

### On-beat with B-roll on top of A-roll
Two video tracks: track 0 is the continuous A-roll (performer); track 1 is the B-roll punching in on beats. Track 0 stays unbroken; track 1 has the beat-grid `<entry>` placements with `audio_index=-1`.

## Pitfalls

- **Cuts almost-on-the-beat**: a frame off at 120+ BPM is audible. Verify by listening with audio markers.
- **Forgetting to mute source audio**: source-clip audio bleeds in and clashes with the music. The `<filter mlt_service="volume" track="0"><property name="gain">0</property></filter>` is essential.
- **Music shorter than video**: trim the video timeline to match. Or pre-extend music (rarely sounds good).
- **Monotonous cadence for 16+ bars**: even great beat-cutting is fatiguing if every cut is the same length. Vary by section.

## See also
- `techniques/beat-edit.md` — when and why
- `techniques/montage-metric.md` *(integrated)* — Eisenstein's grid-based cousin
- `formats/music-video.md` — full archetype
- `scripts/bpm_to_frames.py` — frame grid generator
- `plugins/audio-mastering.md` — `loudness` if music needs target-level normalization
