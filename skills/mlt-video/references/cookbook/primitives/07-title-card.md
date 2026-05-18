# Primitive: title card

## When to use
- Opening title ("Episode 3: The Heist")
- Chapter divider
- Standalone text card with no underlying video

## Mental model

A `qtext` (or `pango`) producer renders text into a frame-sized image. Treat it as a normal producer in a playlist. For text *over* video, see `08-lower-third.md` instead.

## Skeleton

A 2-second title card at 1080p30 (60 frames) with white text on black:

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="title" mlt_service="qtext">
    <property name="text">Episode 3
The Heist</property>
    <property name="family">Helvetica</property>
    <property name="size">120</property>
    <property name="weight">700</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#000000ff</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="pad">40</property>
    <property name="length">60</property>
  </producer>

  <playlist id="main">
    <entry producer="title" in="0" out="59"/>
  </playlist>
</mlt>
```

## Variations
- **Pango markup** (italics, mixed colors): use `pango` producer with `<property name="markup">` and Pango markup syntax.
- **Transparent background**: `<property name="bgcolour">#00000000</property>` — useful when stacking the title on a video track.
- **Multi-line layout**: literal `\n` in `text` works; alignment via `halign`/`valign`.
- **Centered logo + title**: stack two `qtext` producers on different tracks; this is a common opening pattern.
- **Fade in/out**: wrap the title in the fade pattern from `06-fade-from-to-black.md`.

## Pitfalls
- `qtext`/`pango` need the right Qt/font modules; if the title renders as blank or with default font, run `melt -query producer=qtext` to check params, and `fc-list` to verify the font family exists.
- **`length` must be set** on text producers — they're synthetic and have no implicit duration.

## See also
- `primitives/08-lower-third.md` (text over running video)
- `primitives/30-end-card.md` (title at the end with CTA)
- `techniques/title-sequence.md` (extended opening sequence)
