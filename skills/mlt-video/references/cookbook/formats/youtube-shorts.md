# Format: YouTube Shorts / TikTok / Instagram Reels (vertical short)

## Target

9:16 vertical, 1080×1920, 30 fps, H.264 + AAC mp4. Duration ≤ 60 seconds (YouTube Shorts) or ≤ 90 seconds (Reels).

## Why this archetype

Vertical short-form retention is the most ruthless in video: the first **2–3 seconds determine 60%+ of completion rate**. The format is hook-first, payoff-fast, with text overlays for muted viewers and a tight loop or CTA at the end.

## Structure

```
[0..3s]    HOOK              — visual disruption, text overlay, immediate context
[3..50s]   PAYOFF / CONTENT  — fast cuts, on-beat if music-driven, baked text captions
[50..60s]  PUNCHLINE/CTA     — payoff line or "follow for more"
```

Rules:
- Every line of dialog gets a baked-in text overlay (most viewers are muted)
- Cuts every 1–3 seconds for the entire duration
- Captions positioned in the **center vertical band**, not the lower third (UI overlays cover lower third)
- Music or trending audio is essentially required
- Optional: end with a moment that primes re-watch (loop, "did you catch the…?", visual gag)

## Composed XML skeleton

A 30-second vertical Short with a hook clip, three content clips, and a payoff:

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="vertical_1080p30" width="1080" height="1920"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="9" display_aspect_den="16"
           colorspace="709"/>

  <!-- Source clips are 16:9; reframe to 9:16 (see primitives/27-vertical-from-horizontal.md) -->
  <producer id="hook"  mlt_service="avformat"><property name="resource">/abs/hook.mp4</property></producer>
  <producer id="c1"    mlt_service="avformat"><property name="resource">/abs/c1.mp4</property></producer>
  <producer id="c2"    mlt_service="avformat"><property name="resource">/abs/c2.mp4</property></producer>
  <producer id="c3"    mlt_service="avformat"><property name="resource">/abs/c3.mp4</property></producer>
  <producer id="payoff" mlt_service="avformat"><property name="resource">/abs/payoff.mp4</property></producer>
  <producer id="music"  mlt_service="avformat"><property name="resource">/abs/trending.mp3</property></producer>

  <!-- Hook caption (highest impact) -->
  <producer id="cap_hook" mlt_service="qtext">
    <property name="text">YOU'VE BEEN DOING THIS WRONG</property>
    <property name="family">Inter</property>
    <property name="size">110</property>
    <property name="weight">900</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#000000aa</property>
    <property name="olcolour">#000000ff</property>
    <property name="outline">4</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="pad">30</property>
    <property name="length">90</property>
  </producer>
  <producer id="cap_1" mlt_service="qtext">
    <property name="text">First, do this.</property>
    <property name="family">Inter</property>
    <property name="size">90</property>
    <property name="weight">700</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#00000099</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">180</property>
  </producer>
  <!-- ... cap_2, cap_3, cap_payoff with similar structure ... -->

  <playlist id="track_video">
    <entry producer="hook"   in="0" out="89"/>    <!-- 0..3s: hook -->
    <entry producer="c1"     in="0" out="179"/>   <!-- 3..9s -->
    <entry producer="c2"     in="0" out="179"/>   <!-- 9..15s -->
    <entry producer="c3"     in="0" out="299"/>   <!-- 15..25s -->
    <entry producer="payoff" in="0" out="149"/>   <!-- 25..30s -->
  </playlist>

  <playlist id="track_captions">
    <entry producer="cap_hook" in="0" out="89"/>
    <entry producer="cap_1"    in="0" out="179"/>
    <!-- ... -->
  </playlist>

  <playlist id="track_music" hide="video">
    <entry producer="music" in="0" out="899"/>     <!-- 30s of music -->
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_video"/>
      <track producer="track_captions"/>
      <track producer="track_music"/>
    </multitrack>

    <!-- Captions composited centered with a pop animation -->
    <transition mlt_service="qtblend" in="0" out="-1" a_track="0" b_track="1">
      <property name="rect">0/35%:100%x30%:100</property>
      <property name="distort">0</property>
    </transition>

    <!-- Music ducked under any speech; pump up for big moments -->
    <filter mlt_service="volume" track="2">
      <property name="gain">0.7</property>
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
melt project.mlt -consumer avformat:short.mp4 \
  vcodec=libx264 acodec=aac \
  crf=20 preset=medium pix_fmt=yuv420p \
  ab=192k \
  movflags=+faststart
```

For TikTok specifically, also acceptable: H.265 in mp4 with hardware decode support on modern devices.

## Variations
- **Square (1:1) for Instagram feed** instead of 9:16: change profile to `1080×1080`, `display_aspect_num/den="1"/"1"`.
- **Beat-synced cuts**: use `techniques/beat-edit.md` to lock cuts to the music's downbeats. Especially effective at 100–140 BPM songs.
- **Caption styling per phrase**: each caption can have its own font weight, color, position — easy with distinct `qtext` producers.
- **Loop-friendly ending**: the payoff frame composition matches the hook frame so the auto-replay feels intentional.

## Pitfalls
- **Slow hook**: a 3-second slow start kills 80%+ of viewers. Open at the peak moment.
- **Captions in the lower third**: hidden behind the platform's UI overlays. Center them vertically (35–55% Y).
- **Hard cut without music sync**: feels random. Either commit to beat-locking or hide the cuts with whip-pan transitions.
- **Wrong aspect** at upload: a 16:9 video uploaded to Shorts gets pillarboxed by the platform — bad for retention. Always render at 9:16.

## See also
- `primitives/27-vertical-from-horizontal.md` — reformatting source
- `techniques/beat-edit.md` — beat-synced cuts
- `formats/tiktok-reels.md` — closely related archetype (this same skeleton works)
- `formats/social-ad.md` — paid-ad variant with CTA
