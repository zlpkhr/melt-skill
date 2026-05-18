# Recipe: split edit (J-cut and L-cut audio offset)

Implements the audio-leads-video (J-cut) and audio-trails-video (L-cut) patterns. Used by `techniques/j-cut.md`, `techniques/l-cut.md`, and most dialogue editing.

## The mechanic

Three tracks: one video track with a hard cut between scenes, and **two audio tracks** — one for each scene's audio — with offset starts/ends so the audio cut doesn't align with the video cut.

A `mix` transition between the two audio tracks gives a clean handoff in the overlap region.

## J-cut: audio of scene B starts before video of scene B

Scene A video ends frame 119. Scene A audio ends frame 119. Scene B audio starts frame 105 (14 frames early). Scene B video starts frame 120.

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <!-- profile ... -->

  <!-- Video producers with audio dropped (audio comes from separate tracks) -->
  <producer id="A_v" mlt_service="avformat">
    <property name="resource">/abs/sceneA.mp4</property>
    <property name="audio_index">-1</property>
  </producer>
  <producer id="B_v" mlt_service="avformat">
    <property name="resource">/abs/sceneB.mp4</property>
    <property name="audio_index">-1</property>
  </producer>

  <!-- Audio-only producers from the same sources -->
  <producer id="A_a" mlt_service="avformat">
    <property name="resource">/abs/sceneA.mp4</property>
    <property name="video_index">-1</property>
  </producer>
  <producer id="B_a" mlt_service="avformat">
    <property name="resource">/abs/sceneB.mp4</property>
    <property name="video_index">-1</property>
  </producer>

  <!-- Video track: hard cut at frame 120 -->
  <playlist id="track_v">
    <entry producer="A_v" in="0" out="119"/>
    <entry producer="B_v" in="0" out="-1"/>
  </playlist>

  <!-- Audio A: 0..119 -->
  <playlist id="track_a1" hide="video">
    <entry producer="A_a" in="0" out="119"/>
  </playlist>

  <!-- Audio B: starts 14 frames early (105) -->
  <playlist id="track_a2" hide="video">
    <blank length="105"/>
    <entry producer="B_a" in="0" out="-1"/>
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_v"/>
      <track producer="track_a1"/>
      <track producer="track_a2"/>
    </multitrack>
    <!-- 14-frame audio crossfade in the overlap (105..119) -->
    <transition mlt_service="mix" in="105" out="119" a_track="1" b_track="2">
      <property name="start">1</property>
      <property name="end">0</property>
    </transition>
  </tractor>
</mlt>
```

## L-cut: audio of scene A continues after video of scene A

Mirror image. Scene A audio extends to frame 145; scene B audio starts at frame 146.

```xml
<!-- Same producers as J-cut -->

<playlist id="track_v">
  <entry producer="A_v" in="0" out="119"/>
  <entry producer="B_v" in="0" out="-1"/>
</playlist>

<!-- Audio A trails: 0..145 -->
<playlist id="track_a1" hide="video">
  <entry producer="A_a" in="0" out="145"/>
</playlist>

<!-- Audio B starts at 146 -->
<playlist id="track_a2" hide="video">
  <blank length="146"/>
  <entry producer="B_a" in="0" out="-1"/>
</playlist>

<tractor id="main">
  <multitrack>
    <track producer="track_v"/>
    <track producer="track_a1"/>
    <track producer="track_a2"/>
  </multitrack>
  <!-- Optional crossfade in overlap (131..145) -->
  <transition mlt_service="mix" in="131" out="160" a_track="1" b_track="2">
    <property name="start">1</property>
    <property name="end">0</property>
  </transition>
</tractor>
```

## Variations

- **No crossfade**: drop the `mix` transition. Works when scene B opens with a clean sound (door slam, scream, distinctive musical hit).
- **Longer / shorter offset**: 8 frames = subtle, 30+ frames = pronounced foreshadow or trail.
- **Both J and L on the same cut**: an L-cut with the trailing audio actually being scene B's audio early — rarely useful, almost always confusing.

## Pitfalls

- **Forgetting `audio_index=-1` on the video producers**: the source audio bleeds through the video track and doubles up with the dedicated audio tracks. Always strip audio from video-only and video from audio-only.
- **Audio click without `mix`**: hard audio edits at non-zero amplitudes click. Use mix or cut on silence.
- **Mismatched `in` between video and audio of the same source**: keep `in="N"` consistent between `B_v` and `B_a` to avoid sync drift.

## See also
- `techniques/j-cut.md` — when to use audio-leads
- `techniques/l-cut.md` — when to use audio-trails
- `techniques/katz_osteen` *(integrated)* — dialogue editing principles
- `primitives/10-music-bed.md` — multi-track audio basics
- `plugins/audio-mastering.md` — `mix` transition deep-dive
