# Track model

This file explains how tracks, multitracks, and transition routing work — the part of MLT that most often confuses agents.

## A track is just a playlist

Inside a `<multitrack>`, every track is a producer-of-frames. Usually it's a `<playlist>` (a sequence of entries and blanks), but it can also be a single `<producer>`, a nested `<tractor>`, or a `<chain>`.

```xml
<multitrack>
  <track producer="track_v0"/>   <!-- playlist of video clips -->
  <track producer="track_v1"/>   <!-- playlist with the title overlay -->
  <track producer="bgm"/>        <!-- single audio producer -->
</multitrack>
```

## Track indices are 0-based and positional

The order of `<track>` elements determines the index. The first `<track>` is index 0, the second is 1, etc. Transitions and filters reference tracks **by index**, never by id.

## Z-order

In the absence of explicit transitions, **higher-numbered tracks appear on top of lower-numbered tracks** in the rendered output. Convention:

| Track | Role |
|---|---|
| 0 | Background (often a black `colour:` producer) |
| 1 | Main video |
| 2 | Title / overlay |
| 3 | Logo / watermark |
| 4+ | Audio (often with `hide="video"`) |

You can deviate from this — MLT doesn't care — but consistency makes the XML readable.

## Hide video or audio

```xml
<track producer="bgm" hide="video"/>     <!-- audio only -->
<track producer="silent_clip" hide="audio"/>  <!-- video only -->
```

Use `hide="video"` for music beds, voice-over tracks, etc. Use `hide="audio"` when an asset has unwanted audio (e.g., a stock B-roll clip).

## Transition wiring: a_track and b_track

A transition combines two tracks. Properties:

- `a_track`: the **source/background** track index (lower in z-order, usually). The transition outputs on this track.
- `b_track`: the **overlay/foreground** track index.

```xml
<transition mlt_service="luma" in="60" out="89" a_track="0" b_track="1"/>
```

This says: between timeline frames 60 and 89, dissolve from track 0 into track 1.

For a *crossfade between two clips on the same logical "video" layer*, the typical setup is:

```
Track 0: blank ... | clip_b ...
Track 1: clip_a    | blank ...
                   ^ overlap window
Transition: a_track=0 b_track=1 over the overlap window
```

Both clips live on different track indices during the overlap; the transition merges them.

## Audio transitions

The `mix` transition is the audio crossfade. Same `a_track`/`b_track` pattern:

```xml
<transition mlt_service="mix" in="60" out="89" a_track="0" b_track="1">
  <property name="start">0</property>
  <property name="end">1</property>
</transition>
```

A common pattern: a long-running `mix` transition over the whole timeline to merge a music bed with the video's audio:

```xml
<transition mlt_service="mix" in="0" out="-1" a_track="0" b_track="2">
  <property name="always_active">1</property>
</transition>
```

`always_active=1` keeps the transition engaged regardless of which side has audio.

## Filter on a track

Inside a `<tractor>` (not inside a playlist), a `<filter>` with a `track` attribute applies to just that track index:

```xml
<filter mlt_service="brightness" track="0">
  <property name="level">1.05</property>
</filter>
```

Without `track`, the filter applies to the tractor's final output (post-multitrack, post-transitions). Use this for a project-wide color grade or final loudness normalize.

## Filter attached to an entry

If you only want an effect on one clip:

```xml
<entry producer="clip_a" in="0" out="119">
  <filter mlt_service="brightness">
    <property name="level">0.9</property>
  </filter>
</entry>
```

The filter inherits the entry's range automatically.

## Common pitfalls

- **`a_track == b_track`**: the transition will fail. Tracks must be distinct.
- **Transitions need overlap**: if both tracks have a `<blank>` over the transition's range, the result is empty.
- **More than two tracks under one transition**: a single transition handles exactly two. For three-way compositions (e.g., PiP over background + title overlay), stack multiple transitions.
- **Wrong z-order**: if your overlay disappears, check whether its track index is *higher* than the layer you want it on top of.
- **Audio missing**: confirm the audio track isn't hidden via `hide="audio"`. For a music bed under video, the music track usually has `hide="video"` (it's audio-only) and gets mixed in via a `mix` transition.
