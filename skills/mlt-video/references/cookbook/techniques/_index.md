# Techniques — editing craft

The techniques layer teaches **how to think about a cut**: when to make it, why, what trade-offs each choice carries. It is concept-only. No XML lives here — for implementation see `../primitives/` (single mechanisms) or `../recipes/` (multi-track compositions).

The library is organized by source / school of thought. Multiple sources often cover the same ground from different angles; reading two perspectives on the same topic is usually more valuable than reading just one.

## Reading order for a new editor

1. **Thompson** — *Grammar of the Edit* — the unifying framework. The "six factors of every cut" is the closest thing the field has to a checklist.
2. **Reisz & Millar** — *The Technique of Film Editing* — the foundational vocabulary of classical continuity (180-rule, 30-rule, eyeline match, etc.). Everything builds on this.
3. **Dmytryk** — *On Film Editing* — the seven rules. Compact, opinionated, still right.
4. **Murch** — *In the Blink of an Eye* — the modern reframing of editing as emotion-first.
5. **Eisenstein** — *Film Form* / *The Film Sense* — montage as meaning-generation. Goes beyond narrative continuity.
6. **Katz & O'Steen** — *Film Directing: Shot by Shot* / *The Invisible Cut* — scene-level construction, dialogue editing.
7. **Modern** — Tony Zhou, Hollyn, Stork, Curtis — contemporary practice and the platform era.

## Index by source

### Murch — emotion-first cutting (1992)
- `murch/rule-of-six.md` — the hierarchy: emotion > story > rhythm > eye-trace > 2D screen > 3D space
- `murch/emotion-first.md` — why emotion outweighs every other consideration
- `murch/blink-theory.md` — what blinking tells us about cut placement
- `murch/eye-trace.md` — managing the audience's gaze across cuts
- `murch/displacement-not-too-similar.md` — "subtle or total, never in-between"
- `murch/editing-as-visual-music.md` — rhythm and pace as composition
- `murch/cutting-in-silence.md` — assembling dialogue with sound muted
- `murch/dissolve-as-emotional-release.md` — when a dissolve is preferable to a cut
- `murch/editor-as-audience-proxy.md` — the editor's primary qualification
- `murch/dont-fix-while-learning.md` — first assembly as a learning pass

### Dmytryk — the seven rules (1984)
- `dmytryk/rule-1-positive-reason.md` — never cut without a reason
- `dmytryk/rule-2-cut-long-not-short.md` — err toward keeping a frame too long
- `dmytryk/rule-3-cut-in-movement.md` — cut on motion
- `dmytryk/rule-4-fresh-over-stale.md` — prefer the fresh angle when in doubt
- `dmytryk/rule-5-begin-end-with-continuing-action.md` — overlap action across cuts
- `dmytryk/rule-6-values-over-matches.md` — emotional values trump literal continuity
- `dmytryk/rule-7-substance-before-form.md` — meaning before mechanics
- `dmytryk/dissolves-why-how-and-if.md` — when dissolves are warranted
- `dmytryk/dialogue-cut-on-the-reaction.md` — cutting to the listener
- `dmytryk/montage-hollywood-vs-eisenstein.md` — Dmytryk on both montage traditions

### Reisz — classical continuity (1953)
- `reisz/180-degree-rule.md` — axis of action
- `reisz/30-degree-rule.md` — minimum angle change to avoid jump cuts
- `reisz/match-on-action.md` — cutting mid-motion
- `reisz/eyeline-match.md` — gaze as cut motivator
- `reisz/shot-reverse-shot.md` — dialogue coverage pattern
- `reisz/screen-direction.md` — left/right continuity
- `reisz/establishing-shot.md` — wide → medium → close grammar
- `reisz/cutaway-and-insert.md` — narrative function of cutaways
- `reisz/continuity-vs-discontinuity.md` — when to break the rules
- `reisz/motivated-cut.md` — every cut needs a reason

### Eisenstein — montage as meaning (1925–1949)
- `eisenstein/metric-montage.md` — fixed-frame-count cutting
- `eisenstein/rhythmic-montage.md` — cuts on internal motion
- `eisenstein/tonal-montage.md` — cuts on emotional dominant
- `eisenstein/overtonal-montage.md` — synthesis of metric + rhythmic + tonal
- `eisenstein/intellectual-montage.md` — juxtaposition producing abstract ideas
- `eisenstein/vertical-montage.md` — sound and picture as orthogonal axes
- `eisenstein/kuleshov-effect.md` — meaning emerges from juxtaposition
- `eisenstein/montage-of-attractions.md` — psychological-impact selection
- `eisenstein/collision-of-shots.md` — dialectical montage as operating principle

### Thompson — Grammar of the Edit (2009)
- `thompson/purpose-of-editing.md` — what editing fundamentally accomplishes
- `thompson/six-factors-of-every-cut.md` — the master framework (information, motivation, composition, sound, angle, continuity)
- `thompson/motivation-as-cut-driver.md` — visual and audio motivation
- `thompson/sound-as-cut-motivator.md` — sound's distinct role in driving cuts
- `thompson/new-information-rule.md` — every new shot must contain new information
- `thompson/five-edit-categories.md` — action, screen position, form, concept, combined
- `thompson/cut-types-action-pov-match.md` — named cuts catalog
- `thompson/cutting-in-cutting-out.md` — separate craft of in-points and out-points
- `thompson/j-cut-l-cut.md` — sound-led transitions
- `thompson/five-cs-of-cinematography-for-editors.md` — Mascelli's framework for editors

### Katz / O'Steen — scene and dialogue (1991 / 2009)
- `katz_osteen/coverage.md` — the master + close-ups + reverses + inserts pattern
- `katz_osteen/triangle-system.md` — three camera positions inside 180°
- `katz_osteen/subject-placement-composition.md` — composition in service of cutting
- `katz_osteen/invisible-cut.md` — the best cut is the one you never see
- `katz_osteen/dialogue-return-to-speaker.md` — when to return, when not to
- `katz_osteen/cutting-on-question-answer.md` — Q&A beats as pace lever
- `katz_osteen/reaction-shots.md` — when the response is the point
- `katz_osteen/j-l-cuts-dialogue-overlap.md` — split edits as invisible smoothing

### Modern — post-2010 practice
- `modern/lean_forward_moment.md` — Hollyn's emotional engagement principle
- `modern/edgar_wright_visual_comedy.md` — cuts as punchlines (Tony Zhou)
- `modern/jackie_chan_action_editing.md` — wide framing, legibility-first action
- `modern/bayhem_chaos_cinema.md` — Michael Bay style + intensified continuity
- `modern/mtv_music_video_grammar.md` — beat-driven editing substrate
- `modern/hook_editing_first_three_seconds.md` — TikTok/Reels/Shorts retention
- `modern/pattern_interrupt.md` — modern jump-cut family (sudden zooms, freezes)
- `modern/tease_payoff_structure.md` — open loops; Breaking Bad cold open lineage
- `modern/b_roll_cadence.md` — the 10–15 second rule
- `modern/visual_essay_argument_editing.md` — Nerdwriter / Tony Zhou structure
- `modern/adam_curtis_archival_juxtaposition.md` — "all roll is B-roll"
- `modern/streaming_era_pacing.md` — Gilligan slow-burn vs Netflix second-screen
- `modern/errol_morris_interrotron_reenactment.md` — interview rig + stylized reenactment

### Standalone / non-source-attributed
- `smash-cut.md` — abrupt audio-visual jolt
- `jump-cut.md` — deliberate temporal discontinuity within a shot
- `cross-cutting.md` — parallel action / suspense
- `beat-edit.md` — BPM-locked cutting (see also `modern/mtv_music_video_grammar.md`)
- `talking-head-with-broll.md` — A-roll + B-roll spine (see also `modern/b_roll_cadence.md`)
- `whip-pan-transition.md` — motion-blur dissolve
- `passage-of-time.md` — slow dissolve, fade-through-black, interstitial card

## How to use these in practice

When the user asks for an edit:
1. Identify the **format** (`../formats/`) closest to the goal
2. Read the **techniques** relevant to that format's choices — usually one or two from each of: continuity, Murch, modern
3. Pick **primitives** and **recipes** for the implementation
4. Author the XML

For an interview cleanup, that path looks like:
- Format: `../formats/interview-doc.md` *(planned)* — sets the overall shape
- Techniques: `katz_osteen/dialogue-return-to-speaker.md`, `modern/b_roll_cadence.md`, `dmytryk/rule-2-cut-long-not-short.md`
- Recipes: `../recipes/broll-cover.md`, `../recipes/split-edit.md`
- Primitives: `../primitives/08-lower-third.md`, `../primitives/10-music-bed.md`

For a music video:
- Format: `../formats/music-video.md`
- Techniques: `modern/mtv_music_video_grammar.md`, `eisenstein/metric-montage.md`, `beat-edit.md`
- Recipes: `../recipes/beat-grid-cuts.md`
- Primitives: `../primitives/22-speed-ramp.md`

## What's missing

This library covers narrative, dialogue, documentary, music video, and platform-short editing. It does **not** cover:
- Trailer cutting (covered in `../formats/trailer.md` as a complete archetype)
- Sports highlight editing (the closest is `modern/mtv_music_video_grammar.md` + `beat-edit.md`)
- Reality-TV editing (frankenbiting, manufactured-tension grammar) — no canonical sources
- News editing (cuts-on-podium, B-roll-over-VO standards) — covered loosely by `katz_osteen` dialogue work

If you write an edit in one of those genres, fall back to first principles: information (Thompson), motivation (Thompson + Dmytryk), emotion (Murch).
