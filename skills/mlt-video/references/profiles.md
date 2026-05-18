# Profiles

A profile pins down the project's geometry (width × height), frame rate (as a num/den fraction), interlacing, pixel aspect ratio, display aspect ratio, and colorspace. Every producer normalizes to it; every consumer outputs at it (unless overridden).

## Where the profile comes from (priority order)

1. `<mlt profile="name">` attribute in the XML (highest)
2. `<profile .../>` element inside the XML
3. `-profile name` flag on the melt CLI
4. `MLT_PROFILE` environment variable
5. `mlt_profile=name` property on the consumer
6. `dv_pal` default (lowest)

## Built-in profiles

Run `melt -query profiles` for the full list on the local install. Common ones:

| Name | Resolution | FPS | Progressive | Notes |
|---|---|---|---|---|
| `dv_pal` | 720×576 | 25 | no | Legacy default |
| `dv_ntsc` | 720×480 | 29.97 | no | Legacy NTSC |
| `atsc_720p_50` | 1280×720 | 50 | yes | |
| `atsc_720p_60` | 1280×720 | 60 | yes | |
| `atsc_1080p_24` | 1920×1080 | 24 | yes | Cinematic |
| `atsc_1080p_25` | 1920×1080 | 25 | yes | EU broadcast |
| `atsc_1080p_30` | 1920×1080 | 30 | yes | **Default for this skill** |
| `atsc_1080p_50` | 1920×1080 | 50 | yes | |
| `atsc_1080p_60` | 1920×1080 | 60 | yes | |
| `hdv_1080_25p` | 1440×1080 | 25 | yes | HDV with non-square pixels |
| `square_pal` | 768×576 | 25 | yes | Square-pixel PAL |
| `uhd_2160p_30` | 3840×2160 | 30 | yes | 4K, often present |

## Embedded `<profile>` (preferred)

Pinning the profile inside the XML makes the project self-contained:

```xml
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>
  ...
</mlt>
```

Use `frame_rate_num=30000 frame_rate_den=1001` for true NTSC 29.97. Use `frame_rate_num=24000 frame_rate_den=1001` for true 23.976.

## Custom profile file

A profile file is a plain text key=value list:

```
description=Vertical 1080p30
frame_rate_num=30
frame_rate_den=1
width=1080
height=1920
progressive=1
sample_aspect_num=1
sample_aspect_den=1
display_aspect_num=9
display_aspect_den=16
colorspace=709
name=vertical_1080p30
```

Load it by path:

```bash
MLT_PROFILE=./vertical_1080p30.profile melt project.mlt -consumer ...
melt -profile ./vertical_1080p30.profile project.mlt -consumer ...
```

## Consumer overrides

After a profile is chosen, you can still override individual fields on the consumer:

```bash
melt project.mlt -consumer avformat:out.mp4 width=854 height=480 r=24
```

The producer side does not see these overrides — only the consumer (encoder) does. So the project still renders internally at the project profile, then scales/converts at the consumer stage.

## When mixing source frame rates

If your inputs are mixed (e.g., 24p clips and 30p clips), MLT does the right thing: each producer is normalized to the project profile fps. You don't need to pre-convert. Note that this means some clips may have frame-blending or duplication; for highest quality across mixed-fps projects, transcode to a uniform fps first.
