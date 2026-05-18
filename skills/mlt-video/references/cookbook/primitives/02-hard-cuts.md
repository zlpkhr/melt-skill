# Primitive: N clips back-to-back, no transitions

## When to use
- Concat multiple clips with no fades or effects between
- The "boring but correct" baseline before adding any technique
- Music videos and fast-cut content where hard cuts are the style

## Skeleton

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="c1" mlt_service="avformat">
    <property name="resource">/abs/clip1.mp4</property>
  </producer>
  <producer id="c2" mlt_service="avformat">
    <property name="resource">/abs/clip2.mp4</property>
  </producer>
  <producer id="c3" mlt_service="avformat">
    <property name="resource">/abs/clip3.mp4</property>
  </producer>

  <playlist id="main">
    <entry producer="c1" in="0" out="149"/>   <!-- first 5s -->
    <entry producer="c2" in="0" out="89"/>    <!-- 3s -->
    <entry producer="c3" in="60" out="179"/>  <!-- 4s, starting 2s in -->
  </playlist>
</mlt>
```

## Variations
- **Drop a clip mid-sequence**: omit its entry. The remaining entries still play in order.
- **Insert a gap**: `<blank length="30"/>` between entries (becomes silence/black).
- **Reuse a clip**: a second `<entry producer="c1" in="200" out="299"/>` references the same producer.

## Pitfalls
- Frame counts are **inclusive**: 150 frames = `in=0 out=149`, not `out=150`.
- Audio sample-rate mismatches across clips can introduce clicks at hard cuts. If you hear them, add a 1-frame audio crossfade (see `primitives/04-crossfade.md`).

## See also
- `primitives/03-trim-and-reorder.md` (slip/slide adjustments)
- `techniques/jump-cut.md` (intentional hard cuts within the same source)
