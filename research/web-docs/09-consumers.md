# Source: https://www.mltframework.org/plugins/PluginsConsumers/

# MLT Consumer Plugins

## Primary
- **avformat** — FFmpeg output for encoding to files/streams
- **sdl2** — SDL2 playback window (real-time monitoring; default)
- **xml** — Serializes composition to XML
- **null** — Discards output (testing)
- **multi** — Multiple simultaneous outputs

## Hardware / specialized
- **decklink** — Blackmagic Design
- **jack** — Professional audio routing
- **rtaudio** — Cross-platform audio
- **sdl2_audio** — Audio-only playback
- **qglsl** — Qt OpenGL rendering context
- **cbrts** — MPEG2-TS encoding
- **blipflash** — Flash media output

## Deprecated
- SDL (use sdl2)
- XGL

## avformat consumer key parameters

Common name=value pairs for `-consumer avformat:out.mp4`:
- `vcodec` — video codec (libx264, libx265, prores_ks, h264_videotoolbox, ...)
- `acodec` — audio codec (aac, libmp3lame, libopus, libvorbis, ...)
- `b` / `vb` — overall / video bitrate
- `ab` — audio bitrate
- `crf` — quality factor for x264/x265
- `preset` — encoder preset (libx264: ultrafast..veryslow)
- `pix_fmt` — pixel format (yuv420p typical)
- `f` — container format (mp4, mov, mkv, webm)
- `g` — GOP size
- `r` — output frame rate (overrides profile)
- `s` — output resolution (overrides profile, e.g., 854x480)
- `threads` — encoder thread count
- `movflags` — e.g., `+faststart` for web mp4

`melt -query consumer=avformat` lists the full set on the installed system.
