# Technique: cross-cutting (parallel action)

## What it is

Cross-cutting alternates between two or more scenes happening in **different locations at the same diegetic time**. The audience reads the alternation as simultaneous and connected — the heist crew working *while* the cops close in *while* the alarm timer counts down. Tension emerges from withholding what's happening "elsewhere."

## When to use

- Two or more storylines that will converge
- Suspense by making the audience worry about a parallel event (the ticking bomb)
- Comparison or contrast (rich vs. poor, predator vs. prey, hero vs. villain prep)
- Action climaxes where multiple threads need to land together
- Establishing connections the characters themselves haven't recognized

## How editors think about this

Cross-cutting is structurally close to Eisenstein's intellectual montage (`eisenstein/intellectual-montage.md`) — both rely on juxtaposition to produce meaning the audience constructs from the editing rather than from any single shot. The Kuleshov effect (`eisenstein/kuleshov-effect.md`) is the underlying principle: meaning emerges from *adjacency*.

Pioneered by D.W. Griffith and refined throughout the 20th century. The *Godfather*'s baptism scene cross-cuts a religious ceremony with simultaneous murders; *Inception* nests cross-cuts at multiple time scales; *Breaking Bad* uses cross-cuts to build the parallel routines of meth-cooks and DEA agents.

The defining variable is **cut tempo**. Cross-cuts almost always start slow (long stretches per location), accelerate as tension rises (shorter stretches, more frequent alternation), and climax in very rapid alternation just before the two threads converge. Holding constant tempo throughout feels mechanical; the build is the structural payoff.

Each location keeps its own audio — that's how the audience tracks them. A unifying music score *over* the cross-cut can bind the threads emotionally, but the diegetic audio of each scene should remain present and identifiable.

Thompson's "new information rule" (`thompson/new-information-rule.md`) is binding: every return to a thread should add something. Returning to a location merely because it's "that location's turn" — without progressing the action there — wastes the cut.

The cross-cut ends in one of three ways: convergence (the two storylines meet in the same physical space), resolution-and-cut (one storyline ends, the other carries the remaining time), or a hard tonal break (cross-cuts feed into a smash cut to a single thread). Convergence is the most common.

## Practical application

- Introduce each location clearly before alternating — at least 4–6 seconds per thread on the first pass — so the audience knows what they're tracking.
- Plan the tempo arc: slow → fast → rapid → resolution. Don't lock cadence.
- Each return to a thread must show progress. If nothing has changed in that location, don't cut to it.
- Keep diegetic audio per thread. Add a unifying score on top if you need emotional binding.
- For sustained climaxes (4+ bars of rapid alternation), pre-compute the frame cadence on a grid so cuts don't drift.
- End on the most dramatic convergence, not on whichever thread you happened to be on.

## Pitfalls

- **Constant tempo** — cross-cuts at uniform pace feel mechanical. The accelerating cadence is most of the effect.
- **Confusing the audience** about which thread is which. Distinct lighting, color, and location characteristics are essential.
- **Mismatched audio levels** between threads ruin the parallel effect. Normalize loudness across all source clips before placing them.
- **Cutting just to alternate** — Thompson's new-information rule: every return must advance the thread.
- **Too many threads** — three is the maximum the audience can reliably track. Four is possible with very clear visual differentiation; five is overload.

## Source

- D.W. Griffith — pioneered in *The Birth of a Nation* (1915) and *Intolerance* (1916)
- Sergei Eisenstein — *Film Form* (1949) — built the theoretical frame
- Modern examples: *The Godfather* (Coppola, 1972), *Inception* (Nolan, 2010), *Breaking Bad* (Gilligan, 2008–2013)

## See also

- `eisenstein/intellectual-montage.md` — meaning through juxtaposition
- `eisenstein/kuleshov-effect.md` — the underlying principle
- `eisenstein/metric-montage.md` — fixed cadence as a building block
- `thompson/new-information-rule.md` — every cut earns its place
- `modern/streaming_era_pacing.md` — modern serial-drama uses of cross-cutting
- `../formats/trailer.md` — trailers often use cross-cutting at the climax
- `../primitives/02-hard-cuts.md` — the mechanical implementation (variable-duration entries)
