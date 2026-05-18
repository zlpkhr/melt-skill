# Primitive: crossfade (dissolve) between two clips

## When to use
- Soften scene change
- Show passage of time (a few seconds elapsed)
- Standard A→B transition when hard cuts feel too abrupt

## Mental model

Two clips overlap on **different tracks** during the transition window. A `luma` transition (without a resource bitmap) blends them based on a linear ramp. A parallel `mix` transition crossfades the audio.

```
track 0:  [clip A.................]
track 1:                  [clip B.................]
                          ^^^^^^^^^
                          dissolve window (e.g., 30 frames = 1s)
```

## Skeleton

A 1-second (30-frame) crossfade at 30 fps. Clip A is 5s, clip B starts 4s in (so they overlap for 1s):

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="A" mlt_service="avformat">
    <property name="resource">/abs/clipA.mp4</property>
  </producer>
  <producer id="B" mlt_service="avformat">
    <property name="resource">/abs/clipB.mp4</property>
  </producer>

  <playlist id="track0">
    <entry producer="A" in="0" out="149"/>   <!-- clip A: frames 0..149 = 5s -->
  </playlist>
  <playlist id="track1">
    <blank length="120"/>                     <!-- silence/black 0..119 = 4s -->
    <entry producer="B" in="0" out="149"/>   <!-- clip B: frames 120..269 = 5s -->
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track0"/>
      <track producer="track1"/>
    </multitrack>
    <transition mlt_service="luma" in="120" out="149" a_track="0" b_track="1"/>
    <transition mlt_service="mix"  in="120" out="149" a_track="0" b_track="1">
      <property name="start">0</property>
      <property name="end">1</property>
    </transition>
  </tractor>
</mlt>
```

Total timeline: 270 frames = 9s. Clip A plays alone for 4s, both clips dissolve for 1s, clip B plays alone for 4s.

## Variations
- **Longer/shorter dissolve**: change the `<blank length>` to delay clip B and adjust `transition in/out` to match the overlap.
- **Asymmetric audio fade**: separate audio tracks and use `mix` with different `start`/`end`.
- **Softer dissolve curve**: use `qtblend` instead of `luma` with `rect` opacity keyframes (linear works, but you can `~=` for spline).

## Pitfalls
- **No overlap = no transition**: if clip A ends at frame 149 on track 0 and clip B starts at frame 150 on track 1, there's nothing for the transition to blend. The dissolve window needs **both** tracks live.
- **Transition tracks must differ**: `a_track == b_track` errors out.
- **Audio click without `mix`**: video-only dissolve still cuts the audio hard. Always pair with `mix`.

## See also
- `primitives/05-wipe.md` (luma with a bitmap)
- `primitives/06-fade-from-to-black.md` (fade through black)
- `techniques/j-cut.md`, `techniques/l-cut.md` (asymmetric audio/video edges)
