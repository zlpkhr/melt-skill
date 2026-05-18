# Technique: smash cut

## What it is

A smash cut is an **abrupt, deliberately jarring** transition between two clips — usually loud-to-silent, action-to-stillness, or silent-to-loud. The opposite of a dissolve. The harshness of the transition is the point: it shocks, surprises, or signals a tonal break.

## When to use

- **Comedy**: setup beat → unexpected reaction shot or punchline scene
- **Horror**: tension build → sudden reveal or jump scare
- **Action**: quiet anticipation → explosion or chaos
- **Title drop**: long cold open → smash to title card with stinger
- **Tonal pivot**: any moment when the new scene's tone must register *immediately*

## How editors think about this

Where most cuts work by being invisible (`katz_osteen/invisible-cut.md`), the smash cut works by being maximally visible. Both audio and picture cut hard at the same frame, and the *contrast* between what came before and what comes after is the entire payload.

Sound is the load-bearing element. A smash cut without an audio shift reads as a regular hard cut. The expected pattern is:
- **Loud → silent**: outgoing scene at peak amplitude; new scene opens with silence (often a 1-second silent beat before any new sound).
- **Silent → loud**: held quiet beat ends with sudden loud sound on the cut (stinger, explosion, scream).
- **Music change**: outgoing music cuts mid-bar; new scene's track begins on the cut.

Thompson's "sound as cut motivator" (`thompson/sound-as-cut-motivator.md`) treats sound as a first-class driver of editing decisions; the smash cut takes that to an extreme. Dmytryk would warn that an unmotivated smash cut violates rule 1 (`dmytryk/rule-1-positive-reason.md`); the rule is satisfied when the contrast itself carries narrative weight.

The classic comedy variant lets the smash cut do the joke — character says "there's no way I'm doing that," smash cut to character doing exactly that. The implied ellipsis is the punchline.

## Practical application

- End the outgoing scene on a beat — a held expression, a peak of motion, a closing word — not mid-action.
- Open the new scene with maximum tonal contrast: silent if the prior scene was loud, loud if it was quiet, different lighting, different framing.
- For title smash cuts, drop to silent black for 15–30 frames before the title appears, and place a stinger sound on the title's first frame.
- Cut picture and audio on the same frame. No audio crossfade.

## Pitfalls

- **Audio crossfade ruins the smash.** A `mix` transition between the outgoing and incoming audio softens precisely what the smash cut is supposed to deliver.
- **Treating any abrupt cut as a smash cut.** Smash cuts are unusual; they earn their shock. Used too often, they read as bad pacing, not craft.
- **Smash-cutting between similar shots.** The effect depends on contrast — visual, tonal, or sonic. Two similar scenes smash-cut feel like a continuity error.
- **Buildup ends quietly.** A smash from quiet to silent has no contrast to exploit. Make sure the outgoing scene is loud or dramatic.

## Source

- Genre filmmaker and editor convention; not codified in a single canonical text. Closest classical analogue: Eisenstein's "collision of shots" (`eisenstein/collision-of-shots.md`).

## See also

- `eisenstein/collision-of-shots.md` — the conceptual precursor (cut as conflict, not continuity)
- `murch/cutting-in-silence.md` — adjacent principle: silence as a cut motivator
- `thompson/sound-as-cut-motivator.md` — sound as a first-class cut driver
- `../recipes/smash-to-title.md` — implementation for "smash to title with stinger"
- `../primitives/02-hard-cuts.md` — the underlying mechanism
- `../primitives/07-title-card.md` — title producer
