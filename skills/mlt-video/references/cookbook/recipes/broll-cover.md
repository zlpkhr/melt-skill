# Recipe: B-roll cover over A-roll

The foundational structure of interviews, talking-head videos, documentaries, and most YouTube long-form. Used by `techniques/talking-head-with-broll.md`.

## The mechanic

Two video tracks. Track 0 = A-roll (the speaker, continuous, with their audio). Track 1 = B-roll (cutaway footage) placed at specific timeline positions, **with its audio dropped** (`audio_index="-1"`). The B-roll covers the A-roll visually while the A-roll's audio runs unaffected.

```
T0 (A-roll): [.........speaker continuous.............]
T1 (B-roll):         [B-roll 1]    [B-roll 2]    [B-roll 3]
                       covers       covers        covers
```

## XML

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt>
  <!-- profile ... -->

  <!-- A-roll: keeps audio -->
  <producer id="aroll" mlt_service="avformat">
    <property name="resource">/abs/interview.mp4</property>
  </producer>

  <!-- B-roll: audio dropped so it doesn't fight A-roll's audio -->
  <producer id="b1" mlt_service="avformat">
    <property name="resource">/abs/broll1.mp4</property>
    <property name="audio_index">-1</property>
  </producer>
  <producer id="b2" mlt_service="avformat">
    <property name="resource">/abs/broll2.mp4</property>
    <property name="audio_index">-1</property>
  </producer>
  <producer id="b3" mlt_service="avformat">
    <property name="resource">/abs/broll3.mp4</property>
    <property name="audio_index">-1</property>
  </producer>

  <playlist id="track_aroll">
    <entry producer="aroll" in="0" out="-1"/>
  </playlist>

  <playlist id="track_broll">
    <blank length="900"/>                          <!-- silent until 30s @ 30fps -->
    <entry producer="b1" in="0" out="149"/>       <!-- 30..35s -->
    <blank length="450"/>                          <!-- gap 35..50s -->
    <entry producer="b2" in="60" out="239"/>      <!-- 50..56s -->
    <blank length="1800"/>                         <!-- gap 56..116s -->
    <entry producer="b3" in="0" out="299"/>       <!-- 116..126s -->
  </playlist>

  <tractor id="main">
    <multitrack>
      <track producer="track_aroll"/>
      <track producer="track_broll"/>
    </multitrack>
    <!-- No transition needed: B-roll on the higher track covers A-roll's video.
         A-roll audio is unaffected because B-roll has audio_index=-1. -->
  </tractor>
</mlt>
```

## Variations

### B-roll with natural-sound bed (texture, not foreground)
Don't mute the B-roll. Add a `mix` transition under it at 20% B-roll volume:

```xml
<transition mlt_service="mix" in="900" out="1049" a_track="0" b_track="1">
  <property name="start">0.2</property>
  <property name="end">0.2</property>
</transition>
<!-- repeat per B-roll segment -->
```

Or keep `audio_index=-1` on the B-roll but add a separate natural-sound producer on track 2.

### Soft B-roll boundaries (dissolve in/out instead of hard cut)
Replace each B-roll `<entry>` with a 5-frame `luma` dissolve at start and end. Needs an additional track to perform the cross-track dissolve.

### A-roll with jump-cut tightening
Replace the single `<entry producer="aroll" in="0" out="-1"/>` with a sequence of `<entry>` items that skip pauses. See `techniques/jump-cut.md`. The B-roll then conveniently hides those jump cuts.

### Multiple B-rolls concurrent (PiP + cutaway)
Stack more tracks. Track 2 = PiP webcam, track 3 = full-screen B-roll. Both `audio_index=-1`. Z-order: track 3 (B-roll cutaway, full frame) covers everything when present; track 2 (PiP corner) lives in a small corner when B-roll is absent.

## Pitfalls

- **Forgetting `audio_index=-1`**: B-roll audio bleeds in and fights the narration. Single most common mistake.
- **B-roll too long**: a cutaway exceeding 8–10 seconds drifts the viewer away from the speaker. Cut back to A-roll.
- **B-roll without intent**: each insert should illustrate what's being said. Random pretty footage feels unmotivated.
- **A-roll has dead air during B-roll**: viewers feel abandoned. Either cut the silence (jump cut) or fill with a music bed.

## See also
- `techniques/talking-head-with-broll.md` — when and why
- `techniques/jump-cut.md` — tightening A-roll
- `recipes/split-edit.md` — for softer B-roll boundaries with audio leak
- `formats/youtube-longform.md` — full archetype using this recipe
- `formats/interview-doc.md` — documentary variant
