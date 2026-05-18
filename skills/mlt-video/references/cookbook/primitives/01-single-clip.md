# Primitive: render a single clip

## When to use
- Smoke test that the toolchain works end-to-end
- "Just re-encode this file to mp4"
- Establishing baseline before adding edits

## Skeleton

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>
  <producer id="clip_a" mlt_service="avformat">
    <property name="resource">/abs/path/to/input.mp4</property>
  </producer>
  <playlist id="main">
    <entry producer="clip_a"/>
  </playlist>
</mlt>
```

Render:

```bash
melt project.mlt -consumer avformat:out.mp4 vcodec=libx264 acodec=aac crf=20
```

## Variations
- **Trim**: `<entry producer="clip_a" in="30" out="299"/>` keeps frames 30..299 (270 frames = 9s at 30fps).
- **Different profile**: swap `<profile .../>` or use `-profile atsc_1080p_25`.
- **No audio**: add `<property name="audio_index">-1</property>` on the producer.

## Pitfalls
- Forgetting absolute paths. MLT resolves relative paths against the working directory of `melt`, not the XML file's location, unless `<mlt root="...">` is set.
- Profile/source resolution mismatch produces scaled output silently.

## See also
- `primitives/02-hard-cuts.md` (add more clips)
- `references/profiles.md` (pick a profile)
