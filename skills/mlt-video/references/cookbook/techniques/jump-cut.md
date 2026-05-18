# Technique: jump cut

## What it is

A jump cut is a **hard cut within what was once a single continuous shot**, removing a chunk of time. Both sides of the cut have similar framing, so the subject appears to "jump" forward in time. In classical narrative cinema this was treated as an editing error (Reisz's 30-degree rule, `reisz/30-degree-rule.md`); modern vlog and explainer editing uses it deliberately to tighten pacing.

## When to use

- **Tightening a monologue or talking head** — cut out pauses, ums, restarts
- **Removing dead air** in tutorials, screen recordings, podcasts with video
- **Energy and pacing** in vlog content; visible jumps signal "this is edited, not raw"
- **Deliberate discontinuity** (Godard's *Breathless* — jump cuts as a stylistic statement)

## How editors think about this

A jump cut is the result of breaking Reisz's 30-degree rule on purpose. The audience would normally read same-framing-cut as a continuity error, but in three modern contexts they accept it:

1. **The footage is obviously a talking head.** When the speaker is centered, looking into the camera, and on a fixed background, the jumps read as "the editor trimmed the dead air," not as broken footage. The audience is in on it.
2. **The cuts come in a rhythm.** A single jump cut might confuse; a series of 4–8 jump cuts within 20 seconds becomes the texture, and the audience reads them as energy, not error.
3. **The jumps land on natural pause boundaries.** Cutting mid-word is jarring. Cutting between sentences, at the end of a thought, or on an inhale is invisible to most viewers.

Tony Zhou's analysis of contemporary vloggers (covered in `modern/pattern_interrupt.md` and `modern/b_roll_cadence.md`) treats jump cuts as the modern jump-cut family — including sudden zooms, freeze frames, and text pops — all of which interrupt continuity to refresh attention. The shared mechanism: every few seconds, do something the audience didn't expect.

Murch's rule of six (`murch/rule-of-six.md`) puts emotion above continuity in the cutting priorities. A jump cut that preserves emotion and accelerates pace is worth the small continuity violation it incurs.

For dialogue scenes between two people, jump cuts within a single character's coverage feel wrong even in modern work — audiences expect coverage to come from multiple angles. Jump cuts work best when the speaker is alone or directly addressing the camera.

## Practical application

- Cut on natural pauses — between sentences, at the end of a thought, on an inhale — not mid-word.
- For pure jump-cut style, use the same source producer multiple times with different `in`/`out` ranges in a single playlist.
- For hidden-jump-cut style, place a B-roll cutaway over the jump (see `katz_osteen/dialogue-return-to-speaker.md` and `../recipes/broll-cover.md`).
- For talking-head vlog energy, target one jump cut every 3–8 seconds for the first minute, easing off later.
- Stay consistent: small jumps (few frames) feel like errors; big jumps (full sentences) feel intentional. Pick one register.

## Pitfalls

- **Mid-word cuts** — extremely jarring. Always cut on a pause.
- **Over-cutting** — too many jumps in a short span and the viewer reads it as broken footage rather than tightening.
- **Inconsistent jump magnitudes** mix "looks like an error" with "looks intentional." Pick a register and stay there.
- **Mismatched lighting or audio levels across takes** — jump cuts only work within a single continuous take. Across takes the change in lighting/levels reads as a mistake.
- **Using jump cuts on coverage you could B-roll cover** — when you have cutaway footage, hiding the jump is almost always better.

## Source

- Pioneered by Jean-Luc Godard in *Breathless* (1960) as a deliberate violation of classical continuity.
- Modern usage codified in YouTube/vlog practice; see Tony Zhou's *Every Frame a Painting* and Casey Neistat's vlog style.

## See also

- `reisz/30-degree-rule.md` — the rule jump cuts deliberately break
- `modern/pattern_interrupt.md` — the broader family jump cuts belong to
- `modern/b_roll_cadence.md` — covering jumps with B-roll
- `katz_osteen/dialogue-return-to-speaker.md` — when to cut from speaker vs. cutaway
- `murch/rule-of-six.md` — why emotion trumps continuity
- `../recipes/broll-cover.md` — implementation for hiding jumps
- `../primitives/02-hard-cuts.md` — the underlying mechanism (same-source multi-entry pattern)
