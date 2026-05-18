# Format: slideshow video (photos → video)

## Target

Photo collection turned into a paced video. Common uses: wedding reels, family compilations, real estate listings, before/after, conference talk recap. 16:9 or 9:16.

## Why this archetype

Stills become video through three ingredients: **duration per still**, **motion on each still** (Ken Burns), and **a music bed** that propels the pacing. Without motion, slideshows feel static and dated.

## Structure

```
[opening title]   3..5s — title card or first photo held with fade-in
[main sequence]   N × 4..6s per photo with Ken Burns motion
                  optional: cross-dissolves between photos (subtler than hard cuts)
[closing card]    3..5s — date, names, or "thank you"
```

Pace:
- 4–6 seconds per photo, with motion = sweet spot
- 2–3 seconds = energetic / overwhelm-y
- 8+ seconds = meditative / risk of boredom

## Process

1. Collect photos at consistent orientation (rotate portrait-on-landscape canvas with black bars or pillarbox to fit, or use blur-fill for portrait-in-landscape).
2. Decide pace per photo (driven by music if any).
3. Apply Ken Burns motion to each, alternating direction so successive photos don't feel monotonous.
4. Insert short dissolves between photos (15–30 frames).
5. Add music; trim to total duration.

## Composed XML skeleton

10 photos × 5 seconds each = 50 seconds, plus title and end card:

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="title" mlt_service="qtext">
    <property name="text">Summer 2026</property>
    <property name="family">Playfair Display</property>
    <property name="size">130</property>
    <property name="weight">400</property>
    <property name="style">italic</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#1a1a1aff</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">120</property>
  </producer>

  <producer id="p1" mlt_service="qimage">
    <property name="resource">/abs/photos/01.jpg</property>
    <property name="length">150</property>
  </producer>
  <producer id="p2" mlt_service="qimage">
    <property name="resource">/abs/photos/02.jpg</property>
    <property name="length">150</property>
  </producer>
  <!-- ... p3..p10 ... -->

  <producer id="endcard" mlt_service="qtext">
    <property name="text">Thanks for being here.</property>
    <property name="family">Playfair Display</property>
    <property name="size">72</property>
    <property name="style">italic</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#1a1a1aff</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">90</property>
  </producer>

  <producer id="music" mlt_service="avformat">
    <property name="resource">/abs/music.mp3</property>
  </producer>

  <playlist id="track_video">
    <!-- Title -->
    <entry producer="title" in="0" out="119"/>
    <!-- Photos with Ken Burns; alternate direction -->
    <entry producer="p1" in="0" out="149">
      <filter mlt_service="affine">
        <property name="transition.rect">0~=0/0:100%x100%; -1~=-5%/-3%:110%x110%</property>
        <property name="transition.fill">1</property>
      </filter>
    </entry>
    <entry producer="p2" in="0" out="149">
      <filter mlt_service="affine">
        <property name="transition.rect">0~=-5%/-3%:110%x110%; -1~=0/0:100%x100%</property>
        <property name="transition.fill">1</property>
      </filter>
    </entry>
    <entry producer="p3" in="0" out="149">
      <filter mlt_service="affine">
        <property name="transition.rect">0~=0/0:100%x100%; -1~=5%/-3%:110%x110%</property>
        <property name="transition.fill">1</property>
      </filter>
    </entry>
    <!-- ... p4..p10 with varied Ken Burns directions ... -->
    <entry producer="endcard" in="0" out="89"/>
  </playlist>

  <playlist id="track_music" hide="video">
    <entry producer="music" in="0" out="-1"/>
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_video"/>
      <track producer="track_music"/>
    </multitrack>
    <!-- Music ducked slightly, fades in at start and out at end -->
    <filter mlt_service="volume" in="0" out="59" track="1">
      <property name="gain">0</property>
      <property name="end">0.7</property>
    </filter>
    <filter mlt_service="volume" in="60" out="-91" track="1">
      <property name="gain">0.7</property>
    </filter>
    <filter mlt_service="volume" in="-90" out="-1" track="1">
      <property name="gain">0.7</property>
      <property name="end">0</property>
    </filter>
  </tractor>
</mlt>
```

For cross-dissolves between photos, split the photos onto two alternating tracks (track_video_a and track_video_b) with `<blank>` offsets, then add `luma` transitions over the overlap windows. See `primitives/04-crossfade.md`.

## Render

```bash
melt project.mlt -consumer avformat:slideshow.mp4 \
  vcodec=libx264 acodec=aac \
  crf=20 preset=medium pix_fmt=yuv420p \
  movflags=+faststart
```

## Variations
- **Beat-locked slideshow**: pace photos to the music's BPM (see `techniques/beat-edit.md`). Each photo lasts exactly one bar.
- **Vertical for socials**: use the 9:16 profile; portrait photos fit naturally, landscape photos get blur-fill.
- **Mixed photos + video clips**: just add `avformat` producers among the `qimage` ones. Same Ken Burns pattern applies (though usually unnecessary for video clips).
- **No music** (silent slideshow): wedding rehearsals, real estate. Keep pacing slow (6–8s/photo) since there's no propulsion.

## Pitfalls
- **Static photos (no Ken Burns)**: video readout reads as a PowerPoint slideshow. Always add motion.
- **All Ken Burns same direction**: pans all going right feels mechanical. Alternate.
- **Mismatched aspect**: portrait photos in landscape canvas look bad without blur-fill or framing.
- **Music too short**: photos run out at full music length or vice versa. Either trim photos or extend music with a fade-out.

## See also
- `primitives/16-ken-burns.md` — the motion primitive
- `primitives/17-slideshow.md` — simpler variant
- `primitives/18-image-sequence.md` — rapid image-sequence (different goal)
- `techniques/beat-edit.md` — music-locked timing
