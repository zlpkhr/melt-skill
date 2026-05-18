# Primitive: Ken Burns effect (pan + zoom on stills)

## When to use
- Still images need motion (documentary, slideshow)
- Adding life to talking-head B-roll of photographs
- Hero shots and intros over a still

## Mental model

Apply an `affine` filter (or `qtblend` transition) to a still image with an animated `rect` that slowly translates and/or scales over the duration of the clip. Two keyframes is enough; spline (`~=`) for smoother feel.

## Skeleton

A still image displayed for 5 seconds (150 frames) with a slow zoom-in and slight pan:

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="photo" mlt_service="qimage">
    <property name="resource">/abs/photo.jpg</property>
    <property name="length">150</property>
  </producer>

  <playlist id="main">
    <entry producer="photo" in="0" out="149">
      <filter mlt_service="affine">
        <property name="transition.rect">0~=0/0:100%x100%; -1~=-5%/-5%:110%x110%</property>
        <property name="transition.fill">1</property>
        <property name="transition.distort">0</property>
      </filter>
    </entry>
  </playlist>
</mlt>
```

The rect starts full-frame and slowly zooms to 110% with a slight offset, creating subtle motion. Spline interpolation (`~=`) makes the motion ease in and out.

## Variations
- **Pan only (no zoom)**: same scale at both keyframes, different X/Y: `0~=0/0:100%x100%; -1~=-10%/0:100%x100%` pans right.
- **Zoom out instead of in**: swap start/end keyframes.
- **Pan across a wide image** (the original Ken Burns photo documentary use): start at one edge, end at the other.
- **Multiple Ken Burns segments per timeline**: each `<entry>` with its own attached `affine` filter, varying direction so successive stills don't feel monotonous.
- **Use `qtblend` transition** instead of `affine` filter when compositing the photo over another layer: same `rect` keyframe syntax.

## Pitfalls
- **Cropping out content**: if you over-zoom, you lose the edges. Keep zoom in the 100%–115% range for subtlety.
- **Aspect mismatch**: portrait photos in a 16:9 frame letterbox unless `fill=1` (zooms to cover). Decide whether you want black bars or fill.
- **Stutter on long pans**: pan distance per frame should be sub-pixel; for distances over 10% of frame width over 150 frames at 30fps that's fine, but very slow pans over long durations can look jittery — use spline.

## See also
- `primitives/17-slideshow.md` (multiple photos with Ken Burns each)
- `primitives/18-image-sequence.md` (rapid image-sequence display)
- `references/keyframes.md` (animated rect grammar)
