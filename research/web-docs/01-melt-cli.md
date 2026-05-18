# Source: https://www.mltframework.org/docs/melt/

# Melt CLI Documentation

## Overview

Melt is a "powerful, if somewhat obscure, multitrack command line oriented video editor" developed as a test tool for the MLT framework.

## Command Line Syntax

```
melt [options] [producer [name=value]]* +
```

## Command-Line Flags and Options

### Help & Information
- `-help` — Display usage message
- `-version` — Show version and copyright information
- `-query` — List all registered services
- `-query "consumers" | "consumer"=id` — List consumers or show specific consumer info
- `-query "filters" | "filter"=id` — List filters or show specific filter info
- `-query "producers" | "producer"=id` — List producers or show specific producer info
- `-query "transitions" | "transition"=id` — List transitions or show info
- `-query "profiles" | "profile"=id` — List profiles or show specific profile info
- `-query "presets" | "preset"=id` — List presets or show specific preset info
- `-query "formats"` — List audio/video formats
- `-query "audio_codecs"` — List available audio codecs
- `-query "video_codecs"` — List available video codecs

### Logging & Debugging
- `-debug` — Set logging level to debug
- `-quiet` — Set logging level to quiet
- `-verbose` — Set logging level to verbose
- `-loglevel "quiet" | "panic" | "fatal" | "error" | "warning" | "info" | "verbose" | "debug" | "timings"`
- `-progress` — Display progress alongside position information
- `-silent` — Suppress position/transport help display

### Track Management
- `-track` — Add a standard track
- `-audio-track` or `-hide-video` — Add audio-only track
- `-video-track` or `-hide-audio` — Add video-only track
- `-null-track` or `-hide-track` — Add hidden track
- `-blank frames` — Add blank silence to current track

### Filters
- `-filter filter[:arg] [name=value]*` — Add filter to current track
- `-attach filter[:arg] [name=value]*` — Attach filter to last created service
- `-attach-cut filter[:arg] [name=value]*` — Attach filter to a cut
- `-attach-track filter[:arg] [name=value]*` — Attach filter to entire track
- `-attach-clip filter[:arg] [name=value]*` — Attach filter to producer

**Filter Behavior:** "Filters always guarantee that for every frame they receive, they output precisely one frame. Never more, never less, ever."

### Transitions
- `-transition id[:arg] [name=value]*` — Add transition between tracks
- `-mix length` — Add mix (transition) between last two cuts
- `-mixer transition` — Specify transition type for mix

**Transition Behavior:** "Transitions collect frames from two tracks and output 1 modified frame on 'a track' and 1 unmodified frame on 'b track'."

### Chains & Links
- `-chain id[:arg] [name=value]*` — Add producer as chain
- `-link id[:arg] [name=value]*` — Add link to chain

### Clip Operations
- `-join clips` — Join multiple clips into one cut
- `-remove` — Remove most recent cut
- `-repeat times` — Repeat last cut
- `-split relative-frame` — Split last cut into two cuts
- `-swap` — Rearrange last two cuts

### Output & Serialization
- `-consumer id[:arg] [name=value]*` — Set output consumer (sink)
- `-serialise [filename]` — Write commands to text file

### Configuration
- `-profile name` — Set processing settings
- `-repository path` — Set directory of MLT modules
- `-group [name=value]*` — Apply properties repeatedly to following services
- `-setlocale` — Make numeric strings locale-sensitive
- `-jack` — Enable JACK transport synchronization
- `-getc` — Get keyboard input using getc

## Producers

Producers generate frames from source material. Syntax allows specifying producer type explicitly:

```
melt file                          # Automatic detection
melt avformat:file.mpeg            # Force specific producer
```

### Common Producer Properties
- `in` — In point (frame number)
- `out` — Out point (frame number)
- `length` — Total length (usually automatic)

### Multiple Producers
```
melt a.dv b.mpg c.png
melt a.dv in=50 out=100 b.mpg out=500 c.png out=500
```

MLT automatically normalizes output (rescaling images, resampling audio) to match consumer requirements.

## Consumers

Default consumer is "sdl2" (playback window). For file output:

```
melt -consumer avformat:output.avi acodec=libmp3lame vcodec=libx264
```

## Properties

Properties assigned to services using name=value pairs:

```
melt file in=50 out=100 something="something else"
```

All services except consumers support `in` and `out` for frame range specification.

## Key Concepts

### General Rules
1. "Order is incredibly important"
2. Error checking on command line parsing is weak
3. Service availability depends on plugins documentation
4. "Producers produce MLT frame objects and consumers consume MLT frame objects"

### Service Terminology
- **Producers** — Files or devices generating frames
- **Filters** — Frame modifiers with 1:1 input/output ratio
- **Transitions** — Combine two track frames into modified output
- **Consumers** — Process and destroy frames; "have no say in the flow of frames"
- **Services** — Collective term; all have properties

## Advanced Usage

### Multitrack Example
```
melt a.dv out=49 \
-track \
-blank 24 b.dv \
-transition luma in=25 out=49 a_track=0 b_track=1
```

Tracks stack vertically; consumer receives frames from highest-numbered track with non-blank frames.

### Mixes
```
melt clip1.dv clip2.dv -mix 25 -mixer luma -mixer mix:-1
```

### Groups
```
melt -group in=0 out=49 clip*
melt -group in=0 out=49 clip* -group -filter greyscale
```

### Attached Filters
```
melt clip1.dv clip2.dv -attach greyscale
melt clip1.dv -attach-cut watermark:+hello.txt -attach-cut invert
```

## Serialization

### Melt Format (preserves command-line shape)
```
melt ... -serialise file.melt
melt file.melt
```

### XML Format (more expressive, portable)
```
melt ... -consumer xml:basic.mlt
```

## Limitations

Filters applied per-track cannot easily composite across all tracks. Workaround: two invocations.

```
melt a.dv -track -blank 100 b.dv -consumer xml:basic.mlt
melt basic.mlt -filter watermark:watermark.png
```

## Notes
- Error checking on command line parsing is weak
- Command line parsing proceeds left-to-right; order matters
