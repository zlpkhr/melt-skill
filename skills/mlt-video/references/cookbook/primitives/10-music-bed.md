# Primitive: music bed under video

## When to use
- Background music underneath dialogue, voiceover, or ambient audio
- Setting tone for a montage
- Any edit where two audio sources need to coexist

## Mental model

Put music on its own audio-only track (`hide="video"`). Add a `mix` transition spanning the timeline that combines source audio (track 1) with the music (a higher track). Optionally tame the music with a `volume` filter so it sits below speech.

## Skeleton

10-second video with music ducked to 30% under it, fading out the music over the last 30 frames:

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="vid" mlt_service="avformat">
    <property name="resource">/abs/clip.mp4</property>
  </producer>
  <producer id="bgm" mlt_service="avformat">
    <property name="resource">/abs/music.mp3</property>
  </producer>

  <playlist id="track_video">
    <entry producer="vid" in="0" out="299"/>      <!-- 10s -->
  </playlist>
  <playlist id="track_music">
    <entry producer="bgm" in="0" out="299"/>
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_video"/>
      <track producer="track_music" hide="video"/>
    </multitrack>
    <!-- duck music to 30% throughout, ramp to 0 in the last second -->
    <filter mlt_service="volume" in="0" out="269" track="1">
      <property name="gain">0.3</property>
    </filter>
    <filter mlt_service="volume" in="270" out="299" track="1">
      <property name="gain">0.3</property>
      <property name="end">0</property>
    </filter>
    <!-- always-active mix lets the music ride continuously alongside source audio -->
    <transition mlt_service="mix" in="0" out="299" a_track="0" b_track="1">
      <property name="always_active">1</property>
      <property name="combine">1</property>
    </transition>
  </tractor>
</mlt>
```

## Variations
- **No source audio (music only)**: add `<property name="audio_index">-1</property>` to `vid`, or drop the source audio with a `<filter mlt_service="volume" track="0"><property name="gain">0</property></filter>`.
- **Voiceover instead of music**: the audio-only track holds the voiceover; don't duck.
- **Ducking on speech**: pair with `techniques/audio-duck.md` for sidechain-style automation.
- **Loop music to fit video duration**: shorter music tracks need `<entry>` repetition with adjusted `in`/`out`, or pre-extend the music with ffmpeg.

## Pitfalls
- Without `hide="video"` on the music track, MLT may try to render it as video (black frames).
- `mix` with `always_active=1` is required for ongoing mixing — otherwise the transition is only active for its `in..out` and may be skipped if one side is empty.
- Music longer than video: trim with `out` on the entry. Music shorter: pre-loop, or accept silence at the tail.

## See also
- `primitives/11-fade-audio.md` (volume keyframes for fades)
- `primitives/12-audio-duck.md` (lower music when speech is present)
- `techniques/talking-head-with-broll.md` (talking head + music)
