# Primitive: speed change (slow motion, fast motion, reverse)

## When to use
- Slow-mo for emphasis or beauty
- Speed up for time-lapse or tutorial scrubbing
- Reverse for stylistic effect

## Mental model

Wrap the source in a `<chain>` (MLT 7+) with a `timewarp` link. Or use the legacy `timewarp` producer.

## Skeleton — slow motion (0.5×)

```xml
<chain id="slow" mlt_service="avformat">
  <property name="resource">/abs/action.mp4</property>
  <link mlt_service="timewarp">
    <property name="speed">0.5</property>
    <property name="pitch">1</property>     <!-- preserve audio pitch -->
  </link>
</chain>

<playlist id="main">
  <entry producer="slow" in="0" out="299"/>
</playlist>
```

A 10-second source becomes a 20-second timeline clip at half speed (300 source frames → 600 timeline frames at 30fps).

## Skeleton — fast (2×)

```xml
<link mlt_service="timewarp">
  <property name="speed">2.0</property>
</link>
```

## Skeleton — reverse (negative speed)

```xml
<link mlt_service="timewarp">
  <property name="speed">-1.0</property>
</link>
```

## Variations — true speed ramp (accelerate into slow-mo)

Speed ramping (changing speed continuously) is not a single property in MLT's `timewarp`; the common workaround is to split the source into segments at different fixed speeds with smooth visual transitions. For one source going from 1× to 0.25× and back:

```
segment 1 (0..119):   normal speed
segment 2 (120..149): 0.5× (transition zone)
segment 3 (150..299): 0.25× (full slow-mo)
segment 4 (300..329): 0.5×
segment 5 (330..449): normal
```

Each segment is its own `<chain>` and `<entry>` with a different `speed`. Crossfade between consecutive segments for invisible joins, or accept the small visual hitch.

For true frame-accurate continuous ramping, render the segments through `melt` separately and intercut. Or pre-process with ffmpeg's `setpts` filter and feed the result back into MLT.

## Variations
- **Slow-mo with frame interpolation** (smoother): when the source fps is lower than project fps, MLT duplicates frames. For higher-quality slow-mo, shoot at 60/120 fps and slow down in a 30 fps project — duplication becomes much rarer.
- **Audio at slow speed**: by default the audio pitches down (or up for fast). Set `pitch=1` to preserve pitch via rubberband.

## Pitfalls
- **Confusion about timeline duration**: at speed=0.5, a 300-frame source occupies 600 timeline frames. At speed=2.0, the same source occupies 150. Plan the playlist around the *timeline-frame* duration, not the source.
- **Reverse direction with audio**: backwards audio is rarely useful. Consider muting the chain's audio for reversed clips.
- **No `pitch=1`**: slow voices get muddy, fast voices get chipmunky. Almost always set pitch preservation.

## See also
- `primitives/23-freeze-frame.md` (extreme slow-mo: speed=0)
- `techniques/speed-ramp.md` (the *technique* — when and why to ramp, not just how)
