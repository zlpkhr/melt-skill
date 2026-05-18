# Walter Murch — Extracted Techniques

These ten files distill the working principles of Walter Murch (editor of *Apocalypse Now*, *The Conversation*, *The Godfather: Part III*, *The English Patient*, *Cold Mountain*) as articulated across his two foundational books: *In the Blink of an Eye* (Silman-James Press, 1992 / 2nd ed. 2001) and Michael Ondaatje's *The Conversations: Walter Murch and the Art of Editing Film* (Knopf, 2002). Murch is the most cited modern voice on editing because his principles are unusually portable: they describe *how editors think*, not *which buttons to press*, which means they survive every shift in tooling.

The files cluster into three layers. **The hierarchy and its top criterion** — `rule-of-six.md` and `emotion-first.md` — establish Murch's central claim that not all editing criteria are equal and that emotion outweighs everything else. **The cut-placement principles** — `blink-theory.md`, `editing-as-visual-music.md`, `cutting-in-silence.md`, `eye-trace.md`, and `displacement-not-too-similar.md` — give five distinct, non-overlapping tools for choosing *where* to cut: blink theory uses cognitive completion as the trigger; visual music uses rhythm; cutting in silence forces decisions on the visible; eye-trace manages audience attention; displacement governs how different two adjacent shots must be. **The editor's stance and process** — `editor-as-audience-proxy.md`, `dont-fix-while-learning.md`, and `dissolve-as-emotional-release.md` — describe the discipline outside any individual cut: how the editor keeps audience perspective, when to defer judgment, and when a dissolve is genuinely the right tool (versus a patch for an awkward cut).

Each file is written to be useful to an editing-LLM that already knows MLT XML. The files teach craft, not implementation: they say "cut where the actor blinks, because the audience just completed a thought," not "use producer:cut at frame X." The XML lives in the primitives layer; the wisdom about *which* primitive, *where*, and *why* lives here.

## Files

- `rule-of-six.md` — Murch's six-criterion hierarchy (emotion 51%, story 23%, rhythm 10%, eye-trace 7%, 2D plane 5%, 3D space 4%); the triage order when criteria conflict.
- `emotion-first.md` — Why emotion outweighs all five other criteria combined; the editor's prime directive.
- `blink-theory.md` — Cuts as the audience's blinks; the moment of cognitive completion as the natural cut point.
- `editing-as-visual-music.md` — Cuts as notes in a temporal composition; rhythm as the delivery of emotion.
- `cutting-in-silence.md` — Assembling dialogue scenes with the sound muted, so visual cuts aren't masked by dialogue.
- `eye-trace.md` — Managing where the audience's gaze travels across a cut; the discipline behind seamless intercutting.
- `displacement-not-too-similar.md` — Cuts must be subtle or total, never in-between; the cognitive basis of the 30-degree rule.
- `dissolve-as-emotional-release.md` — When a dissolve is the right transition (release of tension, time passage) and when it's a patch for a bad cut.
- `editor-as-audience-proxy.md` — Sitting in the dark, avoiding the set, watching dailies once; the discipline of preserving an audience's perspective.
- `dont-fix-while-learning.md` — The first assembly is a learning pass with "eyes half closed"; resist polishing before the whole exists.
