# Primitive: lower third / name banner

## When to use
- Identifying a speaker ("Jane Doe — CEO, Acme Inc.")
- Adding a topic/section banner during a talking head
- Documentary / news / interview style

## Mental model

The lower third is a transparent-background text producer on a higher track, overlaid via `qtblend` (or `affine`) positioned in the lower portion of the frame. Animate opacity via `qtblend.rect` opacity keyframes for fade in/out.

## Skeleton

A lower third appearing from t=2s to t=7s, fading in over 0.5s, holding 4s, fading out 0.5s:

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="bg_video" mlt_service="avformat">
    <property name="resource">/abs/interview.mp4</property>
  </producer>
  <producer id="lower3" mlt_service="qtext">
    <property name="text">Jane Doe
CEO, Acme Inc.</property>
    <property name="family">Helvetica</property>
    <property name="size">56</property>
    <property name="weight">600</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#000000aa</property>     <!-- 67% black -->
    <property name="halign">left</property>
    <property name="valign">bottom</property>
    <property name="pad">24</property>
    <property name="length">150</property>             <!-- 5 seconds -->
  </producer>

  <playlist id="track0">
    <entry producer="bg_video" in="0" out="299"/>      <!-- 10s of video -->
  </playlist>
  <playlist id="track1">
    <blank length="60"/>                                <!-- offset: appears at 2s -->
    <entry producer="lower3" in="0" out="149"/>        <!-- runs from frame 60..209 -->
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track0"/>
      <track producer="track1"/>
    </multitrack>
    <transition mlt_service="qtblend" in="60" out="209" a_track="0" b_track="1">
      <!-- position the band in the lower portion, animate opacity in/out -->
      <property name="rect">0=0/75%:60%x18%:0; 15=0/75%:60%x18%:100; -16=0/75%:60%x18%:100; -1=0/75%:60%x18%:0</property>
    </transition>
  </tractor>
</mlt>
```

Keyframe meaning: at the transition's start (frame 60 absolute, 0 relative), the rect has 0 opacity. Over 15 frames it ramps to 100. It holds at 100 until 16 frames from the end. Over the last 16 frames it fades to 0.

## Variations
- **Solid colored bar background**: stack a `colour:` producer underneath the text on the same track using a nested tractor, or use the text's `bgcolour` with `#aarrggbb` alpha.
- **Right-aligned**: change `halign` and the rect `X` (e.g., `40%/75%:60%x18%`).
- **Style variants**: use a thin top border via outline color, or duplicate the layer with offset for shadow.
- **Animated swipe-in**: change the rect's X over the fade-in frames so the band slides in from the left.

## Pitfalls
- Track index order matters. The lower third must be on a higher-numbered track than the background video.
- If the lower third never appears, check the `<blank length>` math and the transition's `in`/`out` range.
- Background opacity controlled via `bgcolour` alpha is independent of the rect opacity; they multiply.

## See also
- `primitives/09-burned-in-caption.md` (per-line subtitles)
- `formats/interview-doc.md` (typical interview structure with lower thirds)
