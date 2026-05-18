# Dmytryk — Extracted Editing Techniques

Source: Edward Dmytryk, *On Film Editing: An Introduction to the Art of Film Construction*, Focal Press, 1984. Dmytryk directed and/or edited *The Caine Mutiny*, *Murder, My Sweet*, *Crossfire*, *Broken Lance*, *Mirage*, *The Young Lions*, *The Carpetbaggers*, among others.

## Files

### Dmytryk's Seven Rules of Cutting (one per file)
1. `rule-1-positive-reason.md` — Never make a cut without a positive reason. "The only reason for using another cut is to improve the scene." Long takes are valid; cuts must earn their place.
2. `rule-2-cut-long-not-short.md` — When undecided about the exact frame, cut long rather than short. Trimming is clean; re-adding frames is jumpy.
3. `rule-3-cut-in-movement.md` — The action cut. Cut during motion (body, eye saccade, sharp sound) to ride a sensory diversion. The basis of "smooth" / invisible cutting.
4. `rule-4-fresh-over-stale.md` — Place extra frames at the head of the incoming cut, not the tail of the outgoing one. "In art, the obvious is a sin." Foundation of Dmytryk's pacing.
5. `rule-5-begin-end-with-continuing-action.md` — Open a scene on action already in progress; exit before the actor "lets down." The scene's framework must never be visible.
6. `rule-6-values-over-matches.md` — Cut for dramatic value, not for the cleanest action match. "The film's dramatic requirements should always take precedence over the mere aesthetics of editing." Worked through *Murder, My Sweet*'s neon-flash mismatch.
7. `rule-7-substance-before-form.md` — Substance first, then form. Umbrella principle. Technique exists to serve content, never to display itself.

### Specific topics from the book
8. `dissolves-why-how-and-if.md` — Dmytryk on when a dissolve earns its place vs. when a straight cut is correct. Dissolve lengths, the difference between fades and dissolves, hard vs. soft wipes, and his criticism of fashion-driven transitions.
9. `dialogue-cut-on-the-reaction.md` — Dialogue editing. Cut to the listener before the speaker finishes; the meaning of an English sentence lands before the period. L-cuts on a- and b-tracks. The *Love Affair* exception where looks tell what dialogue conceals.
10. `montage-hollywood-vs-eisenstein.md` — Two unrelated traditions both called "montage." Hollywood montage = transition via clustered dissolves. Eisenstein montage = constructed meaning through juxtaposed straight cuts. Dmytryk's admiration for the latter and his case for its revival.

## How the topics map back to the original brief

- **Seven Rules of Good Cutting** → files 1-7.
- **Dissolves vs. cuts** → file 8 (dissolves) + cross-refs in rules 3, 7.
- **Dialogue editing / cut to the listener** → file 9 (dialogue) + Rule 3 for the look-off.
- **Pacing principles** → not a standalone file. Dmytryk treats pacing as the *compound effect* of Rules 3, 4, 5, and dialogue overlap. The pacing logic lives most explicitly inside `rule-4-fresh-over-stale.md` (no dead tail frames), `rule-5-begin-end-with-continuing-action.md` (no waiting at scene heads/tails), and `dialogue-cut-on-the-reaction.md` (overlap, scoring-aware rough cut pace).
- **Cutting on the motion as a continuity principle** → file 3 (Rule 3), with full mechanism (eye-saccade math, 3-5 frame blind-spot overlap, look-off, sharp-sound cut).
- **Director-editor relationship** → not a standalone file. The substantive concrete advice lives in `rule-1-positive-reason.md` (when a director's "specific" cutting note is incompetent, deliver the *result* the director wanted, not the literal cuts; protect cutaways during production for any scene the director shot too tight). Cross-cutting refs in Rule 5 ("kitchen stove" protection) and Rule 6 (rescuing scenes around continuity errors).
- **Criticism / approval of montage** → file 10. Dmytryk approves of montage; he is critical of its Hollywood degeneration into pretentious transition clichés but praises Eisenstein's constructed-meaning montage and his own *Murder, My Sweet* drug-trip sequence as the form done right.

## Notes for downstream LLM use

- Each rule file follows the same skeleton: what it is, when to use, how editors think about it, practical application, pitfalls, source, see-also.
- Dmytryk's prose is consistently quoted in the "How editors think about this" section. Where a quote is not present, the claim is paraphrased from the chapter directly cited.
- "See also" cross-references use plain names. The links across this folder, the `eisenstein` folder, the `murch` folder, the `reisz` folder, and primitives in the MLT XML skill are intentional but unwired.
