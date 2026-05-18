# Primitive: picture-in-picture (PiP)

## When to use
- Webcam overlay on screen recording
- Reaction-style video with talking head in the corner
- Comparing two angles side by side (variant)

## Mental model

`qtblend` is the modern compositing transition (replaces deprecated `composite`). The B track gets scaled and positioned via the `rect` property; the A track is the background.

## Skeleton

Webcam at 25% size, top-right corner with 5% padding, throughout the timeline:

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="screen" mlt_service="avformat">
    <property name="resource">/abs/screen.mp4</property>
  </producer>
  <producer id="webcam" mlt_service="avformat">
    <property name="resource">/abs/webcam.mp4</property>
  </producer>

  <playlist id="track0">
    <entry producer="screen"/>
  </playlist>
  <playlist id="track1">
    <entry producer="webcam"/>
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track0"/>
      <track producer="track1"/>
    </multitrack>
    <transition mlt_service="qtblend" in="0" out="-1" a_track="0" b_track="1">
      <property name="rect">70%/5%:25%x25%:100</property>
      <property name="distort">0</property>
    </transition>
    <!-- mix audio: both tracks audible. Or drop the webcam audio with audio_index=-1. -->
    <transition mlt_service="mix" in="0" out="-1" a_track="0" b_track="1">
      <property name="always_active">1</property>
      <property name="combine">1</property>
    </transition>
  </tractor>
</mlt>
```

## Variations
- **Bottom-right**: rect `70%/70%:25%x25%:100`
- **Animated drift**: keyframe the rect: `0=70%/5%:25%x25%:100; -1=5%/70%:25%x25%:100`
- **Pop in / out**: animate opacity: `0=70%/5%:25%x25%:0; 15=70%/5%:25%x25%:100; -16=70%/5%:25%x25%:100; -1=70%/5%:25%x25%:0`
- **Rounded shape**: use a `frei0r.*` shape filter on the webcam producer (`shape` filter with a circular mask).
- **Three-up**: more tracks + more `qtblend` transitions, each with a different rect.

## Pitfalls
- Aspect distortion: a 16:9 webcam in a 1:1 box looks wrong unless `distort=0` (default). Pre-crop the webcam if you want a square frame.
- Audio: both source audio tracks remain; if you don't want webcam audio, set `audio_index=-1` on the webcam producer.

## See also
- `primitives/14-watermark.md` (static overlay, similar pattern with logo)
- `primitives/27-vertical-from-horizontal.md` (related: reframing for vertical platforms)
- `techniques/cross-cutting.md` (cutting between rather than overlaying)
