# Technique: talking head with B-roll cover

## What it is

A foundational compositional structure for documentaries, interviews, tutorials, vlogs, and explainers. The **A-roll** (the person on camera) carries the spine of the piece via continuous audio. The **B-roll** (cutaway footage: relevant scenes, screen recordings, illustrations, archival) covers parts of the A-roll's video at chosen moments so the viewer isn't watching a static head for the entire runtime.

## When to use

- Interviews (documentary, journalism, branded)
- YouTube how-to / tutorial videos with screen recording
- Educational explainers with diagrams or slides
- Podcast video with archival cutaways
- Any piece where one person's narration is the through-line

## How editors think about this

The structure rests on a sharp asymmetry between A-roll and B-roll. The A-roll **audio is sacred** — almost never interrupted. Editorial choices about pacing, energy, and clarity all happen in the A-roll audio (jump-cuts to tighten, EQ/compression for clarity, loudness normalization). The A-roll *video* is far less precious; it's the default visual when nothing better is available.

B-roll is the variable that an editor controls. It exists to do three things, in rough priority order:

1. **Illustrate** what the speaker is saying. A speaker mentioning "the kitchen was flooded" pairs naturally with a shot of the flooded kitchen. This is the dominant motivation for B-roll placement.
2. **Cover jump cuts** in the A-roll. If you tightened the speaker's monologue with `techniques/jump-cut.md`, B-roll over the cut hides the discontinuity.
3. **Refresh visual attention.** Even without illustration or jump cuts to hide, the eye gets bored watching a single static frame for 30+ seconds (`modern/b_roll_cadence.md`).

Modern practice puts a soft upper bound on continuous A-roll: roughly 15–25 seconds of head-on speaker before a cutaway is welcome. In the first 60 seconds of a YouTube video, that cadence accelerates to a visual change every 10–15 seconds — retention engineering, not just illustration.

Audio strategy: B-roll usually has its source audio dropped (`audio_index="-1"`) so the A-roll narration runs uninterrupted underneath. Occasionally B-roll's natural sound is mixed in low (15–25% level) for texture — wind, footsteps, ambient room sound. Music beds (`primitives/10-music-bed.md`) run on a separate track at low level under everything, ducking under speech.

Katz's coverage system (`katz_osteen/coverage.md`) is the production-side counterpart: shoot the master + close-ups + reverses on-location specifically *so* the editor has B-roll to cover with. When the agent has limited B-roll, the same structure can be replicated with screen recordings, slide cards, or stock footage.

## Practical application

- Lay down the A-roll on a single video track with continuous audio. Tighten with jump cuts if needed (`techniques/jump-cut.md`).
- Identify the lines that *describe something visual*. Those are the highest-priority B-roll placements.
- Identify the jump-cut moments in the A-roll. B-roll those too if you have appropriate footage.
- Aim for one B-roll insert every 10–25 seconds in the body of the piece; tighter at the open.
- Default to muting B-roll audio. Mix in natural sound only when it adds something specific.
- Run a music bed at -18 to -24 dB under speech; pump up between speech moments.

## Pitfalls

- **Forgetting `audio_index="-1"` on B-roll** — its audio bleeds in and fights the narration. The single most common mistake.
- **B-roll without intent** — pretty footage placed because it's pretty, not because it illustrates anything specific. Reads as unmotivated.
- **B-roll too long** — cutaways exceeding 8–10 seconds drift the viewer away from the speaker. Cut back.
- **Dead air during B-roll** — if the A-roll has a silent moment when B-roll is on screen, the viewer feels abandoned. Either cut the silence (jump cut) or fill with a music bed.
- **Symmetric repetition** — B-roll inserts at perfectly regular intervals (every 12 seconds, every 12 seconds, …) read as mechanical. Vary spacing.

## Source

- Industry standard practice for documentary and television; not codified in a single canonical text
- Walter Murch — *In the Blink of an Eye* — treats this structure as the default for nonfiction
- Norman Hollyn — *The Lean Forward Moment* — the audience-engagement angle (`modern/lean_forward_moment.md`)
- Modern retention engineering: `modern/b_roll_cadence.md`, `modern/hook_editing_first_three_seconds.md`

## See also

- `modern/b_roll_cadence.md` — the 10–15 second rule and platform variants
- `modern/hook_editing_first_three_seconds.md` — opening-minute B-roll density
- `katz_osteen/coverage.md` — the production-side optionality
- `techniques/jump-cut.md` — tightening the A-roll
- `thompson/sound-as-cut-motivator.md` — when sound (not picture) drives the cut
- `../recipes/broll-cover.md` — implementation: multitrack with `audio_index="-1"`
- `../recipes/split-edit.md` — softer B-roll boundaries with audio leak
- `../formats/youtube-longform.md` — full archetype
