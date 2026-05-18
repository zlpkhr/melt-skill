# Primitive: fade from/to black (or any color)

## When to use
- Beginning/end of a video
- Hard scene break (chapter division)
- Transitioning into title cards

## Mental model

Put a `colour:` producer on one track, the content on another, and use a `luma` transition to dissolve between them. Symmetric pattern at the head and tail of the timeline.

## Skeleton

Fade in over 30 frames, content plays, fade out over 30 frames. Clip C is 5 seconds (150 frames).

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="black" mlt_service="color">
    <property name="resource">#000000</property>
    <property name="length">150</property>
  </producer>
  <producer id="C" mlt_service="avformat">
    <property name="resource">/abs/clip.mp4</property>
  </producer>

  <playlist id="bg">
    <entry producer="black" in="0" out="149"/>
  </playlist>
  <playlist id="fg">
    <entry producer="C" in="0" out="149"/>
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="bg"/>
      <track producer="fg"/>
    </multitrack>
    <!-- fade in: 0..29 -->
    <transition mlt_service="luma" in="0" out="29" a_track="0" b_track="1"/>
    <!-- fade out: 120..149, reversed direction -->
    <transition mlt_service="luma" in="120" out="149" a_track="0" b_track="1">
      <property name="reverse">1</property>
    </transition>
    <!-- audio: fade in via volume keyframe -->
    <filter mlt_service="volume" in="0" out="29" track="1">
      <property name="gain">0</property>
      <property name="end">1.0</property>
    </filter>
    <filter mlt_service="volume" in="120" out="149" track="1">
      <property name="gain">1.0</property>
      <property name="end">0</property>
    </filter>
  </tractor>
</mlt>
```

## Variations
- **Fade to white**: change `#000000` to `#ffffff`.
- **Fade through any color**: any hex or named color works (`red`, `#1e2a3a`).
- **Asymmetric**: only fade in (omit the fade-out transition), or only fade out.
- **Slow fade**: lengthen the transition range (e.g., `in="0" out="59"` = 2s fade).
- **Direction**: omit `reverse` for fade-from-black; set `reverse="1"` for fade-to-black. Without reverse, the transition reveals the higher track over the lower; with reverse, it does the opposite.

## Pitfalls
- Forgetting to fade audio leaves a click at the start/end.
- The `length` property on the color producer must be at least as long as the timeline section using it.

## See also
- `primitives/04-crossfade.md` (the same mechanism between two clips)
- `primitives/07-title-card.md` (often paired with fades)
