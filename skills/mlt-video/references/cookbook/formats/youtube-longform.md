# Format: YouTube long-form video

## Target

Long-form (5–25 minute) YouTube video. 16:9, 1080p30, H.264 + AAC mp4.

## Why this archetype

Modern YouTube retention demands: a 3–5 second hook before any intro, fast cuts (every 10–15s at the open), branded intro after the hook (not before), B-roll covering jump-cuts in talking-head sections, lower thirds for chapter markers, music bed under sections, end card with subscribe CTA.

## Structure

```
[0..5s]      HOOK              — most compelling clip, no intro card yet
[5..15s]    BRANDED INTRO     — logo sting, title card, music up
[15s..]    CONTENT BODY      — A-roll + B-roll + lower thirds; jump-cuts to tighten
[end-30s..end-5s] END CARD     — "Subscribe / Watch next" with text and a hold frame
[end-5s..end]   OUTRO STING   — logo, music tail
```

Retention pacing rules:
- Visual change every 10–15 seconds in the first minute, every 20–30 seconds thereafter
- Music bed throughout, ducked under speech; full music in sting-only sections
- Captions baked or sidecar (.srt). Most mobile viewers watch muted.

## Composed XML skeleton

This combines several primitives and techniques. Refer to the linked entries for the per-feature detail.

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <!-- =================== PRODUCERS =================== -->
  <producer id="hook"   mlt_service="avformat"><property name="resource">/abs/hook.mp4</property></producer>
  <producer id="logo"   mlt_service="qimage">  <property name="resource">/abs/logo.png</property>
                                                <property name="length">90</property></producer>
  <producer id="title"  mlt_service="qtext">
    <property name="text">Episode 12: The Real Story</property>
    <property name="family">Inter</property>
    <property name="size">96</property>
    <property name="weight">700</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#00000000</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">90</property>
  </producer>
  <producer id="aroll"  mlt_service="avformat"><property name="resource">/abs/aroll.mp4</property></producer>
  <producer id="b1"     mlt_service="avformat"><property name="resource">/abs/b1.mp4</property>
                                                <property name="audio_index">-1</property></producer>
  <producer id="b2"     mlt_service="avformat"><property name="resource">/abs/b2.mp4</property>
                                                <property name="audio_index">-1</property></producer>
  <producer id="b3"     mlt_service="avformat"><property name="resource">/abs/b3.mp4</property>
                                                <property name="audio_index">-1</property></producer>
  <producer id="bgm"    mlt_service="avformat"><property name="resource">/abs/bed.mp3</property></producer>
  <producer id="endcard" mlt_service="qtext">
    <property name="text">Subscribe for weekly videos.

Watch next ↗</property>
    <property name="family">Inter</property>
    <property name="size">64</property>
    <property name="weight">600</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#101010ff</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">300</property>
  </producer>

  <!-- =================== VIDEO TRACK (A-roll spine) =================== -->
  <playlist id="track_main">
    <entry producer="hook"   in="0"     out="149"/>    <!-- 0..5s: hook -->
    <entry producer="title"  in="0"     out="89"/>     <!-- 5..8s: title card -->
    <entry producer="aroll"  in="0"     out="9000"/>   <!-- 8..308s: body -->
    <entry producer="endcard" in="0"    out="299"/>    <!-- last 10s -->
  </playlist>

  <!-- =================== B-ROLL OVERLAY TRACK =================== -->
  <playlist id="track_broll">
    <blank length="300"/>                               <!-- nothing under hook -->
    <entry producer="b1" in="0" out="119"/>             <!-- 10..14s -->
    <blank length="240"/>
    <entry producer="b2" in="0" out="179"/>             <!-- 22..28s -->
    <blank length="600"/>
    <entry producer="b3" in="0" out="239"/>             <!-- 48..56s -->
    <!-- ... add B-roll inserts throughout the body ... -->
  </playlist>

  <!-- =================== MUSIC BED TRACK =================== -->
  <playlist id="track_music" hide="video">
    <entry producer="bgm" in="0" out="-1"/>
  </playlist>

  <!-- =================== ASSEMBLY =================== -->
  <tractor id="main">
    <multitrack>
      <track producer="track_main"/>
      <track producer="track_broll"/>
      <track producer="track_music"/>
    </multitrack>

    <!-- Music ducked under all speech sections, full during sting-only sections -->
    <filter mlt_service="volume" in="0"  out="149" track="2">
      <property name="gain">0.5</property>          <!-- music up under hook -->
    </filter>
    <filter mlt_service="volume" in="150" out="239" track="2">
      <property name="gain">0.5</property>
      <property name="end">0.3</property>           <!-- transition to ducked -->
    </filter>
    <filter mlt_service="volume" in="240" out="9000" track="2">
      <property name="gain">0.3</property>          <!-- bed under content -->
    </filter>
    <filter mlt_service="volume" in="9001" out="-1" track="2">
      <property name="gain">0.3</property>
      <property name="end">0.7</property>           <!-- music back up for end card -->
    </filter>

    <transition mlt_service="mix" in="0" out="-1" a_track="0" b_track="2">
      <property name="always_active">1</property>
      <property name="combine">1</property>
    </transition>
  </tractor>
</mlt>
```

## Render

```bash
melt project.mlt -consumer avformat:youtube_ep12.mp4 \
  vcodec=libx264 acodec=aac \
  crf=18 preset=slow pix_fmt=yuv420p \
  b=8M ab=192k \
  movflags=+faststart \
  -progress
```

YouTube recommends 8–12 Mbps for 1080p30; `crf=18` lands in that range.

## Variations
- **Multiple lower thirds** for chapter markers: see `primitives/08-lower-third.md`
- **Captions burned in**: use `qtext` filter or `subtitle` filter with an SRT
- **Chapter markers**: YouTube auto-detects timestamp in description; or use `dynamictext` filter to display chapter names
- **Hook variants**: A/B-test with two different `hook` producers

## Pitfalls
- **Intro before hook**: kills retention. Always hook first.
- **B-roll without intent**: every cutaway should illustrate something in the speech. Random pretty footage feels unmotivated.
- **Music too loud**: under-speech bed should be at most 30–40% of speech loudness.

## See also
- `techniques/talking-head-with-broll.md` — the spine
- `techniques/jump-cut.md` — tightening the A-roll
- `primitives/08-lower-third.md` / `primitives/30-end-card.md`
- `formats/explainer-tutorial.md` — variant with screen recording
