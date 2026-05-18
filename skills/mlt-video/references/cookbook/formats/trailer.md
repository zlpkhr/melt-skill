# Format: trailer (film, game, product)

## Target

90 seconds to 2:30, 16:9 1080p (or 4K), cinematic. H.264 mp4 for web, ProRes mov for delivery to platforms.

## Why this archetype

Trailers are structurally rigid. Decades of advertising-craft have settled on a three-act framework with extremely tight pacing:

```
ACT 1 — HOOK & SETUP (0..30%)
  cold open / striking image
  establish protagonist, world, premise
  music: slow build or quiet melody

ACT 2 — ESCALATION (30..75%)
  inciting incident / conflict
  rising stakes
  music: tension builds, often a single sustained note or pulse
  cuts get faster

ACT 3 — CLIMAX & TAG (75..100%)
  rapid montage of high-impact moments (the "smash")
  music swells then cuts to silence on the title
  TITLE CARD with stinger sound
  optional brief outro: release date, "in theaters spring 2026"
```

Two characteristic moments:
- **The first big music drop** at the end of Act 1, where the trailer "starts for real."
- **The smash to title** at the climax, often with a deliberate beat of silence before/after the title.

## Composed XML skeleton

A 90-second trailer skeleton. Times are wall-clock and approximate; convert to frames at 30 fps.

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <!-- music / sound design -->
  <producer id="bed"     mlt_service="avformat"><property name="resource">/abs/score.mp3</property></producer>
  <producer id="stinger" mlt_service="avformat"><property name="resource">/abs/stinger.wav</property></producer>

  <!-- visuals -->
  <producer id="cold_open" mlt_service="avformat"><property name="resource">/abs/coldopen.mp4</property></producer>
  <producer id="setup_a"   mlt_service="avformat"><property name="resource">/abs/setup_a.mp4</property></producer>
  <producer id="setup_b"   mlt_service="avformat"><property name="resource">/abs/setup_b.mp4</property></producer>
  <producer id="incident"  mlt_service="avformat"><property name="resource">/abs/incident.mp4</property></producer>
  <producer id="esc_1"     mlt_service="avformat"><property name="resource">/abs/esc1.mp4</property></producer>
  <producer id="esc_2"     mlt_service="avformat"><property name="resource">/abs/esc2.mp4</property></producer>
  <producer id="esc_3"     mlt_service="avformat"><property name="resource">/abs/esc3.mp4</property></producer>
  <producer id="climax_a"  mlt_service="avformat"><property name="resource">/abs/climax_a.mp4</property></producer>
  <producer id="climax_b"  mlt_service="avformat"><property name="resource">/abs/climax_b.mp4</property></producer>
  <producer id="climax_c"  mlt_service="avformat"><property name="resource">/abs/climax_c.mp4</property></producer>

  <!-- text -->
  <producer id="title" mlt_service="qtext">
    <property name="text">REGRESSION</property>
    <property name="family">Times New Roman</property>
    <property name="size">220</property>
    <property name="weight">900</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#000000ff</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">75</property>
  </producer>
  <producer id="tagline" mlt_service="qtext">
    <property name="text">In theaters this spring.</property>
    <property name="family">Times New Roman</property>
    <property name="size">48</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#000000ff</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">90</property>
  </producer>

  <!-- =================== VIDEO TIMELINE =================== -->
  <playlist id="track_video">
    <!-- ACT 1 (0..27s): slow, atmospheric -->
    <entry producer="cold_open" in="0" out="299"/>   <!-- 10s -->
    <entry producer="setup_a"   in="0" out="239"/>   <!-- 8s -->
    <entry producer="setup_b"   in="0" out="269"/>   <!-- 9s -->

    <!-- ACT 2 (27..67s): escalation, faster -->
    <entry producer="incident"  in="0" out="179"/>   <!-- 6s -->
    <entry producer="esc_1"     in="0" out="119"/>   <!-- 4s -->
    <entry producer="esc_2"     in="0" out="89"/>    <!-- 3s -->
    <entry producer="esc_3"     in="0" out="59"/>    <!-- 2s -->
    <entry producer="esc_1"     in="120" out="179"/> <!-- 2s -->
    <entry producer="esc_2"     in="90"  out="149"/> <!-- 2s -->
    <entry producer="esc_3"     in="60"  out="119"/> <!-- 2s -->

    <!-- ACT 3 (67..90s): rapid climax montage -->
    <entry producer="climax_a"  in="0" out="29"/>    <!-- 1s -->
    <entry producer="climax_b"  in="0" out="29"/>
    <entry producer="climax_c"  in="0" out="29"/>
    <entry producer="climax_a"  in="30" out="44"/>   <!-- 0.5s -->
    <entry producer="climax_b"  in="30" out="44"/>
    <entry producer="climax_c"  in="30" out="44"/>
    <entry producer="climax_a"  in="45" out="59"/>   <!-- another 0.5s round -->
    <entry producer="climax_b"  in="45" out="59"/>

    <!-- SMASH to silence + title (90..92.5s) -->
    <entry producer="title"     in="0" out="74"/>    <!-- 2.5s title hold -->
    <entry producer="tagline"   in="0" out="59"/>    <!-- 2s tagline -->
  </playlist>

  <!-- =================== AUDIO: score then stinger =================== -->
  <playlist id="track_score" hide="video">
    <entry producer="bed"     in="0" out="2699"/>    <!-- 90s of score -->
    <blank length="30"/>                              <!-- 1s of silence -->
    <entry producer="stinger" in="0" out="29"/>      <!-- 1s stinger on title -->
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_video"/>
      <track producer="track_score"/>
    </multitrack>

    <!-- Mute source audio from all video producers -->
    <filter mlt_service="volume" track="0">
      <property name="gain">0</property>
    </filter>

    <!-- Score swells: stay at 0.6 during Act 1, ramp to 1.0 at the drop -->
    <filter mlt_service="volume" in="0" out="809" track="1">
      <property name="gain">0.6</property>
    </filter>
    <filter mlt_service="volume" in="810" out="869" track="1">
      <property name="gain">0.6</property>
      <property name="end">1.0</property>
    </filter>
    <filter mlt_service="volume" in="870" out="2699" track="1">
      <property name="gain">1.0</property>
    </filter>
  </tractor>
</mlt>
```

## Render

```bash
melt project.mlt -consumer avformat:trailer.mp4 \
  vcodec=libx264 acodec=aac \
  crf=18 preset=slow pix_fmt=yuv420p \
  b=12M ab=320k \
  movflags=+faststart
```

For delivery to a platform that wants ProRes 422 HQ:

```bash
melt project.mlt -consumer avformat:trailer.mov \
  vcodec=prores_ks profile=3 acodec=pcm_s24le
```

## Variations
- **Two-drop trailer**: the music swells, drops, swells again, drops harder. Common in action trailers.
- **No dialogue**: pure visual + score. Useful when you don't have voiceover.
- **Quoted dialogue**: short lines from the film, ducked the score under each line.
- **Studio idents**: insert at the very start before the cold open (10s of studio logos).

## Pitfalls
- **No silence before the title**: the silent beat is what makes the title land. Don't fill it with score.
- **Climax montage too long**: more than 20 seconds of rapid cuts exhausts. Find the peak and stop.
- **Tagline before title**: title first, tagline second. The brand name is the punchline.

## See also
- `techniques/montage-metric.md` — the climax pattern
- `techniques/smash-cut.md` — the cut into the title
- `techniques/passage-of-time.md` — for trailers covering multi-day stories
- `primitives/07-title-card.md` — title card mechanic
