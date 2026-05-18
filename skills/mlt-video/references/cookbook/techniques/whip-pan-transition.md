# Technique: whip-pan transition

## What it is

A whip-pan transition simulates a rapid camera whip between two clips, producing the perceptual sense of a single continuous high-velocity pan. Either captured in-camera (the end of clip A pans hard one direction; the start of clip B begins pre-whipped in the same direction and resolves) or synthesized via motion blur and translation.

A modern transition family popularized by vlog creators (Casey Neistat-style) and travel videos.

## When to use

- Energetic vlog transitions between unrelated shots
- Travel videos crossing between locations
- Music video transitions on a strong beat
- When a hard cut feels too dry and a dissolve feels too sleepy
- Comedy: motion as a punchline-pacing device

## How editors think about this

The whip-pan is a member of the broader **pattern-interrupt** family (`modern/pattern_interrupt.md`) — modern transitions that don't try to be invisible. Their job is to refresh attention, signal a deliberate edit, and add kinetic energy. Adjacent members: speed ramps, sudden zooms, freeze-frame holds, RGB shifts.

Two ingredients matter:
1. **Motion match.** If clip A whips left and clip B starts mid-pan to the right, the transition reads as a glitch. Match motion directions.
2. **Sound design.** Silent whip-pans feel limp. A whoosh sound effect on the transition's center frame sells the motion. Without it, the eye sees displacement but the ear doesn't, and the cut feels wrong.

The whip-pan is one of the few transitions that benefits from being **deliberately conspicuous** — opposite of Murch's invisible-cut ideal (`katz_osteen/invisible-cut.md`). Used sparingly, it reads as craft. Overused (more than once every minute or so), it reads as the editor leaning on a crutch.

Captured-in-camera whip-pans are higher quality than synthesized ones — the motion blur is real, the camera artifacts feel authentic. Synthesizing one is possible (motion blur via `box_blur` + horizontal rect translation), but the synthesized version always looks slightly off compared to footage actually shot for the transition. When budget allows, plan the shoot to capture whip-pan transitions in-camera at the edges of intended cuts.

## Practical application

- For captured whip-pans, simply butt the two clips together with a hard cut at the middle of the whip. No transition node needed.
- For synthesized whip-pans, animate a `qtblend` rect over 5–12 frames sliding the new clip in from one side; add a `box_blur` filter with horizontal radius keyframed high during the transition and back to 0 after.
- Add a whoosh sound effect on a parallel audio track, peaking at the transition's center frame.
- Use sparingly — once per major scene change at most. Reserve for moments where the visual energy step-up is justified.

## Pitfalls

- **Direction mismatch** — outgoing motion left, incoming motion right reads as a glitch. Always match.
- **No sound design** — silent whip-pans feel weak. Whoosh on the transition is essential.
- **Over-use** — every other cut as a whip-pan exhausts the audience.
- **Synthesizing when capture would have been better** — if you can plan the shoot, capture whip-pans in-camera. Synthesized whips have a slightly artificial quality.
- **Whip-pan into a static shot** — the energy drop after the whip can feel disappointing. Pair whip-pans with a strong opening beat on the incoming clip (motion, action, music drop).

## Source

- Industry practice in modern vlog and travel video; not codified in canonical editing literature
- Casey Neistat — popularized in late-2010s daily-vlog format
- Adjacent to `modern/pattern_interrupt.md` family

## See also

- `modern/pattern_interrupt.md` — the broader family
- `modern/edgar_wright_visual_comedy.md` — Edgar Wright's similar use of motion as a cut motivator
- `dmytryk/rule-3-cut-in-movement.md` — cutting in motion as a general principle
- `../recipes/whip-pan-blur.md` *(planned)* — synthesized implementation
- `../primitives/22-speed-ramp.md` — pair with speed change for added effect
