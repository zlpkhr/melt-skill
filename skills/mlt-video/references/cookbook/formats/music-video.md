# Format: music video

## Target

Beat-synced visual edit set to a specific song. Aspect ratio depends on platform (16:9 for YouTube, 9:16 for vertical platforms, 1:1 for socials). Duration = song length.

## Why this archetype

Music videos prioritize **musical synchronization** over narrative. Cuts land on beats; ramps land on builds; transitions land on drops. The viewer's perception of "good editing" is dominated by whether the visual rhythm matches the audio.

## Structure

```
[intro]      Quiet section; long takes; single shot or slow ramp-in
[verse 1]    Mid-tempo cuts; establish performer / story / theme
[chorus 1]   Cuts speed up; on every beat or every 2 beats; energy step up
[verse 2]    Return to verse rhythm; introduce new visual elements
[chorus 2]   Higher energy than chorus 1; effects/cuts intensify
[bridge]     Slow / abstract / contrasting visuals; rhythm break
[final chorus / outro]  Highest energy; rapid cuts; resolution / fade
```

The song *is* the storyboard. Don't fight it.

## Process

1. **Analyze the song.** Get the BPM. Identify section boundaries: intro / verse / chorus / bridge / outro. Note major hits, drops, builds, fills.
2. **Plan rhythm tiers** for each section:
   - Intro/bridge: 1–2 cuts every 8 bars (slow)
   - Verse: cut every 2 bars or 1 bar (medium)
   - Chorus: cut every 1 beat or every 2 beats (fast)
   - Drop: cut every half-beat or every beat for 4–8 bars (max)
3. **Calculate frame positions** per section using `frames/beat = (60/BPM) × fps`. See the BPM table in `techniques/beat-edit.md`.
4. **Lay out the music** on a continuous audio track first. Mute source audio of all video producers. The song is sacred.
5. **Cut visuals to land on the beat positions.** Use the music's waveform as the ground truth (`scripts/bpm_to_frames.py` can help generate the grid).

## Composed XML skeleton (excerpt)

A 120 BPM track in 4/4 means 15 frames per beat and 60 frames per bar at 30 fps. A 16-bar intro = 960 frames = 32 seconds.

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="song" mlt_service="avformat">
    <property name="resource">/abs/song.flac</property>
  </producer>

  <producer id="performer" mlt_service="avformat"><property name="resource">/abs/performer_oner.mp4</property></producer>
  <producer id="b_band"    mlt_service="avformat"><property name="resource">/abs/band.mp4</property></producer>
  <producer id="b_action1" mlt_service="avformat"><property name="resource">/abs/action1.mp4</property></producer>
  <producer id="b_action2" mlt_service="avformat"><property name="resource">/abs/action2.mp4</property></producer>
  <producer id="b_landscape" mlt_service="avformat"><property name="resource">/abs/landscape.mp4</property></producer>
  <!-- ... more b-roll ... -->

  <playlist id="track_video">
    <!-- intro: 16 bars (960 frames). Mostly one long take. -->
    <entry producer="performer" in="0" out="599"/>     <!-- 0..20s -->
    <entry producer="b_landscape" in="0" out="359"/>   <!-- 20..32s, dissolves to verse -->

    <!-- verse 1: 16 bars (960 frames). Cut every 2 bars (120 frames). 8 cuts. -->
    <entry producer="performer"  in="600" out="719"/>
    <entry producer="b_action1"  in="0"   out="119"/>
    <entry producer="performer"  in="720" out="839"/>
    <entry producer="b_band"     in="0"   out="119"/>
    <entry producer="performer"  in="840" out="959"/>
    <entry producer="b_action2"  in="0"   out="119"/>
    <entry producer="performer"  in="960" out="1079"/>
    <entry producer="b_band"     in="120" out="239"/>

    <!-- chorus 1: 16 bars. Cut every beat (15 frames). 64 cuts. Rapid alternation. -->
    <entry producer="performer"  in="1080" out="1094"/>
    <entry producer="b_action1"  in="120"  out="134"/>
    <entry producer="performer"  in="1095" out="1109"/>
    <entry producer="b_action2"  in="120"  out="134"/>
    <!-- ... continue alternating every 15 frames ... -->

    <!-- ... verses, bridge, final chorus, outro ... -->
  </playlist>

  <playlist id="track_music" hide="video">
    <entry producer="song"/>            <!-- the entire song, never interrupted -->
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_video"/>
      <track producer="track_music"/>
    </multitrack>
    <!-- Mute video sources entirely; only the song plays -->
    <filter mlt_service="volume" track="0">
      <property name="gain">0</property>
    </filter>
  </tractor>
</mlt>
```

The 64-cut chorus is verbose; in practice, generate the entry list with a script using BPM math rather than typing each.

## Render

```bash
melt project.mlt -consumer avformat:video.mp4 \
  vcodec=libx264 acodec=aac \
  crf=18 preset=slow pix_fmt=yuv420p \
  b=10M ab=320k \
  movflags=+faststart
```

For music videos pay for the higher bitrate (`crf=18`, `b=10M`, `ab=320k`) — visual richness matters and the file is one-and-done.

## Variations
- **Speed-ramped chorus**: see `primitives/22-speed-ramp.md`. Ramping into the drop heightens impact.
- **Color treatment per section**: a different look (cooler verses, warmer choruses) via `lift_gamma_gain` filter on each section.
- **Performance + narrative split**: two storylines (performer + narrative) cross-cut on the beat grid. See `techniques/cross-cutting.md`.
- **Effects on the drop**: a momentary RGB shift, jitter, or strobe right on the drop (using `frei0r.*` filters).

## Pitfalls
- **Cuts almost-on-the-beat**: a frame or two off, at 120+ BPM, is audible. Verify by listening with markers.
- **Same cut tempo for entire song**: monotonous. Vary by section.
- **Drowning out the song**: never let video source audio bleed through. `gain=0` on track 0.

## See also
- `techniques/beat-edit.md` — beat-locked editing fundamentals
- `techniques/montage-metric.md` — Eisenstein cousin of beat editing
- `primitives/22-speed-ramp.md` — drops and builds
- `scripts/bpm_to_frames.py` — frame grid generator
