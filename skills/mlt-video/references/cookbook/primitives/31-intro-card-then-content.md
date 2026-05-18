# Primitive: intro card followed by content

## When to use

You want a self-contained timeline that opens with a title card and then plays one or more clips. This is the most common compositional pattern: title → content. Surprisingly easy to get wrong because beginners reach for tractors and multitracks; you don't need them.

## Mental model

A `<playlist>` plays its `<entry>` elements in order. A title card is just another producer placed at the start of the playlist. **You don't need separate tracks for the title and the content** unless they overlap. Sequential = single playlist.

## Skeleton — title (2s) then two clips

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="title" mlt_service="qtext">
    <property name="text">EPISODE 1</property>
    <property name="family">Helvetica</property>
    <property name="size">160</property>
    <property name="weight">700</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#000000ff</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">60</property>
  </producer>
  <producer id="clipA" mlt_service="avformat">
    <property name="resource">/abs/clipA.mp4</property>
  </producer>
  <producer id="clipB" mlt_service="avformat">
    <property name="resource">/abs/clipB.mp4</property>
  </producer>

  <playlist id="main">
    <entry producer="title" in="0" out="59"/>   <!-- 2s title -->
    <entry producer="clipA" in="0" out="-1"/>   <!-- clipA in full -->
    <entry producer="clipB" in="0" out="-1"/>   <!-- clipB in full -->
  </playlist>
</mlt>
```

That's it. No tractor. No multitrack. The playlist plays each entry in document order.

## Variations

### Fade the title in/out
Wrap the title in the fade pattern from `06-fade-from-to-black.md`. Use a `colour:` producer on a parallel track and a `luma` transition over the first/last 30 frames of the title's range.

### Multiple title beats
Stack more `<entry>` items at the start of the playlist:

```xml
<entry producer="logo" in="0" out="59"/>     <!-- 2s logo -->
<entry producer="title" in="0" out="89"/>    <!-- 3s episode title -->
<entry producer="subtitle" in="0" out="59"/> <!-- 2s subtitle -->
<entry producer="clipA" in="0" out="-1"/>
```

### Title with music (single track of music ducking under content)
A single playlist no longer suffices because you need parallel audio. Switch to a `<tractor>` with a video playlist (title + clips) and an audio playlist (music). See `formats/youtube-longform.md` for the composed pattern.

### Title overlaid on first frame of clip A (no separate card)
Different pattern — use `08-lower-third.md` style positioning instead. The title is a transparent overlay during clip A's first N frames.

## Pitfalls

- **Reaching for tractor/multitrack when not needed**: sequential = single playlist. Parallel = tractor + multitrack.
- **Forgetting `length` on the title producer**: synthetic producers have no implicit duration. Always set `length` ≥ the entry's `out`.
- **`out="-1"` on a synthetic producer**: this means "to end of producer," which for a title means `length-1`. Set `length` first.

## See also
- `07-title-card.md` — the title-only case
- `02-hard-cuts.md` — clip concat without title
- `06-fade-from-to-black.md` — to fade the title in/out
- `formats/youtube-longform.md` — adds music bed + more structure
