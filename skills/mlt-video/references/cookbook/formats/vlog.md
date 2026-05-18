# Format: vlog

## Target

5–15 minute first-person YouTube video. 16:9 1080p30 typically; can be 9:16 for mobile-first creators. H.264 mp4.

## Why this archetype

Vlogs balance **first-person continuity** (one creator's voice, perspective, ongoing day) with **modern editing energy** (jump cuts, B-roll, music, text overlays). The Casey Neistat / Peter McKinnon / Mr. Beast lineage.

## Structure

```
[0..5s]    HOOK              — most surprising/striking moment of the day
[5..15s]   TITLE / CONTEXT   — "Today I'm doing X" with a music sting
[15s..]    BODY              — A-roll (vlog camera) + B-roll (action footage)
                                jump cuts to tighten; whip-pans at major scene changes
                                music bed under most of it
                                lower thirds for chapter divides
[end-20s..] WRAP / CTA       — recap or one-liner + "subscribe / next video"
```

Pacing rules:
- Visual change every 5–10 seconds
- Music ducks under every speech moment; pumps up between
- Whip-pans or speed-ramps at location changes (see `techniques/whip-pan-transition.md`)
- Text overlay emphasis: punchy nouns/numbers in pop-up text on screen

## Composed XML skeleton

This composes elements from many recipes; see linked entries for details.

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <profile description="1080p30" width="1920" height="1080"
           frame_rate_num="30" frame_rate_den="1" progressive="1"
           sample_aspect_num="1" sample_aspect_den="1"
           display_aspect_num="16" display_aspect_den="9"
           colorspace="709"/>

  <producer id="hook"   mlt_service="avformat"><property name="resource">/abs/hook.mp4</property></producer>
  <producer id="aroll"  mlt_service="avformat"><property name="resource">/abs/vlog_camera.mp4</property></producer>
  <producer id="b_loc1" mlt_service="avformat"><property name="resource">/abs/location1.mp4</property>
                                                 <property name="audio_index">-1</property></producer>
  <producer id="b_loc2" mlt_service="avformat"><property name="resource">/abs/location2.mp4</property>
                                                 <property name="audio_index">-1</property></producer>
  <producer id="b_drone" mlt_service="avformat"><property name="resource">/abs/drone.mp4</property>
                                                 <property name="audio_index">-1</property></producer>

  <producer id="title_intro" mlt_service="qtext">
    <property name="text">DAY 47</property>
    <property name="family">Inter</property>
    <property name="size">180</property>
    <property name="weight">900</property>
    <property name="fgcolour">#ffd400ff</property>
    <property name="bgcolour">#00000000</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">60</property>
  </producer>
  <producer id="chapter_1" mlt_service="qtext">
    <property name="text">PART 1: THE SETUP</property>
    <property name="family">Inter</property>
    <property name="size">72</property>
    <property name="weight">700</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#00000099</property>
    <property name="halign">left</property>
    <property name="valign">middle</property>
    <property name="length">90</property>
  </producer>

  <producer id="bgm" mlt_service="avformat"><property name="resource">/abs/upbeat.mp3</property></producer>
  <producer id="whoosh" mlt_service="avformat"><property name="resource">/abs/whoosh.wav</property></producer>

  <playlist id="track_main">
    <entry producer="hook"       in="0" out="149"/>     <!-- 0..5s hook -->
    <entry producer="title_intro" in="0" out="59"/>     <!-- 5..7s title -->
    <entry producer="aroll"      in="120"  out="2519"/> <!-- 7s..87s main A-roll, internal jump cuts -->
    <entry producer="aroll"      in="2640" out="4019"/> <!-- continues; pauses removed -->
    <!-- ... continue with A-roll + cleanup ... -->
  </playlist>

  <playlist id="track_broll">
    <blank length="450"/>                                <!-- nothing under hook + title -->
    <entry producer="b_loc1" in="0" out="119"/>         <!-- 15..19s -->
    <blank length="240"/>
    <entry producer="b_drone" in="0" out="89"/>          <!-- 27..30s drone reveal -->
    <blank length="600"/>
    <entry producer="b_loc2" in="0" out="179"/>          <!-- ~50..56s -->
    <!-- ... -->
  </playlist>

  <playlist id="track_chapters">
    <blank length="900"/>                                <!-- ~30s in -->
    <entry producer="chapter_1" in="0" out="89"/>
    <!-- more chapter cards later -->
  </playlist>

  <playlist id="track_music" hide="video">
    <entry producer="bgm"/>
  </playlist>

  <playlist id="track_sfx" hide="video">
    <!-- whoosh at every location change in B-roll -->
    <blank length="448"/>
    <entry producer="whoosh" in="0" out="14"/>
    <blank length="225"/>
    <entry producer="whoosh" in="0" out="14"/>
    <!-- ... -->
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_main"/>
      <track producer="track_broll"/>
      <track producer="track_chapters"/>
      <track producer="track_music"/>
      <track producer="track_sfx"/>
    </multitrack>

    <!-- Chapter cards: lower-left band with fade -->
    <transition mlt_service="qtblend" in="0" out="-1" a_track="0" b_track="2">
      <property name="rect">0=2%/80%:40%x10%:0; 10=2%/80%:40%x10%:100; -11=2%/80%:40%x10%:100; -1=2%/80%:40%x10%:0</property>
      <property name="distort">0</property>
    </transition>

    <!-- Music ducked under speech everywhere -->
    <filter mlt_service="volume" track="3">
      <property name="gain">0.35</property>
    </filter>

    <transition mlt_service="mix" in="0" out="-1" a_track="0" b_track="3">
      <property name="always_active">1</property>
      <property name="combine">1</property>
    </transition>
    <transition mlt_service="mix" in="0" out="-1" a_track="0" b_track="4">
      <property name="always_active">1</property>
      <property name="combine">1</property>
    </transition>
  </tractor>
</mlt>
```

## Render

Same as YouTube long-form (see `formats/youtube-longform.md`).

## Variations
- **Day-in-the-life**: chronological with morning → night structure; chapters by activity
- **Travel vlog**: locations as chapters; drone footage as B-roll punctuation
- **"What I eat in a day" / "What's in my bag"**: object reveals as the structuring beats
- **Challenge vlog**: stakes established in intro, escalating beats, payoff at end

## Pitfalls
- **Too much A-roll**: 5+ seconds of static talking head loses viewers. Cut to B-roll or apply text overlays.
- **Music not ducked**: speech becomes unintelligible. Always duck.
- **No chapter divides**: viewers lose orientation in a 10+ minute vlog. Visual punctuation matters.

## See also
- `techniques/jump-cut.md` · `techniques/talking-head-with-broll.md` · `techniques/whip-pan-transition.md`
- `primitives/08-lower-third.md`
- `formats/youtube-longform.md` — closely related, less first-person
- `formats/explainer-tutorial.md` — when the vlog is teaching something
