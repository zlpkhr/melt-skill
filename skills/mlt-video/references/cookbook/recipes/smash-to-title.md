# Recipe: smash to title with stinger

Used by `techniques/smash-cut.md` and trailer/horror/comedy openers. Hard cut from buildup → silent black title (1s) → payoff. Stinger sound effect drops on the title.

## The mechanic

A playlist with three sequential entries (buildup, title, payoff) on the video track, and a parallel audio track that swaps the buildup's natural sound for a brief silence + stinger.

The buildup clip plays with its own audio. At the cut to title, the audio source switches to a dedicated stinger producer. The payoff clip plays with its own audio.

## XML

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <!-- profile ... -->

  <!-- Sources -->
  <producer id="buildup_v" mlt_service="avformat">
    <property name="resource">/abs/buildup.mp4</property>
    <property name="audio_index">-1</property>
  </producer>
  <producer id="buildup_a" mlt_service="avformat">
    <property name="resource">/abs/buildup.mp4</property>
    <property name="video_index">-1</property>
  </producer>
  <producer id="payoff_v" mlt_service="avformat">
    <property name="resource">/abs/payoff.mp4</property>
    <property name="audio_index">-1</property>
  </producer>
  <producer id="payoff_a" mlt_service="avformat">
    <property name="resource">/abs/payoff.mp4</property>
    <property name="video_index">-1</property>
  </producer>

  <!-- Title: silent black card, 30 frames = 1s -->
  <producer id="title" mlt_service="qtext">
    <property name="text">THE HEIST</property>
    <property name="family">Helvetica</property>
    <property name="size">220</property>
    <property name="weight">900</property>
    <property name="fgcolour">#ffffffff</property>
    <property name="bgcolour">#000000ff</property>
    <property name="halign">center</property>
    <property name="valign">middle</property>
    <property name="length">30</property>
  </producer>

  <!-- Stinger sound effect -->
  <producer id="stinger" mlt_service="avformat">
    <property name="resource">/abs/stinger.wav</property>
  </producer>

  <!-- Video timeline: buildup (120f) -> title (30f) -> payoff -->
  <playlist id="track_video">
    <entry producer="buildup_v" in="0" out="119"/>
    <entry producer="title" in="0" out="29"/>
    <entry producer="payoff_v" in="0" out="-1"/>
  </playlist>

  <!-- Audio timeline: buildup audio (120f) -> stinger (30f) -> payoff audio -->
  <playlist id="track_audio" hide="video">
    <entry producer="buildup_a" in="0" out="119"/>
    <entry producer="stinger" in="0" out="29"/>
    <entry producer="payoff_a" in="0" out="-1"/>
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_video"/>
      <track producer="track_audio"/>
    </multitrack>
  </tractor>
</mlt>
```

The split video/audio tracks make each part's audio swappable without disturbing the video timeline.

## Variations

### Silent title (no stinger)
Replace the `<entry producer="stinger" .../>` with `<blank length="30"/>`. The drop to silence is itself the punchline.

### Music continues through the title
Add a third track for music; the title doesn't interrupt it. Useful in trailer "swell → cut to title → drop" structures (see `formats/trailer.md`).

### Hold black before title appears
Insert a `colour:` producer on the video track before the title:

```xml
<entry producer="buildup_v" in="0" out="119"/>
<entry producer="black" in="0" out="9"/>      <!-- 10 frames of pure black silence -->
<entry producer="title" in="0" out="29"/>     <!-- title appears -->
<entry producer="payoff_v" in="0" out="-1"/>
```

The 10-frame black gap before the title amplifies the smash.

### Multi-line title with subtitle
Two `qtext` producers on a stacked layout. Or a single `qtext` with `\n` separating lines.

## Pitfalls

- **Audio crossfade ruins the smash**: do NOT add a `mix` transition between buildup audio and stinger. The shock depends on the hard transition.
- **Buildup ends quietly**: smash-cut from quiet to silent has no contrast. The buildup needs to end on a loud or dramatic note.
- **Title hold too long**: 1 second (30 frames at 30fps) is the standard. >2 seconds drains tension.
- **Forgetting `audio_index`/`video_index` separation**: the source video producer's own audio plays alongside the dedicated audio track, doubling the buildup audio.

## See also
- `techniques/smash-cut.md` — when and why
- `primitives/07-title-card.md` — title producer mechanics
- `formats/trailer.md` — typical home of this recipe
- `recipes/split-edit.md` — related audio-track-splitting pattern
