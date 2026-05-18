# Recipes — multi-step compositions

Recipes sit between **primitives** (one mechanism) and **formats** (full archetypes). A recipe composes 2–4 primitives to implement a single editing pattern that needs multiple tracks, multiple effects, or careful timing.

When a technique (e.g., `techniques/j-cut.md`) says "see also: recipes/split-edit.md," the recipe is the implementation. The technique tells you *why* and *when*; the recipe shows *how*.

## Index

| Recipe | Composes |
|---|---|
| [`split-edit.md`](split-edit.md) | Audio-offset pattern for J-cuts and L-cuts |
| [`broll-cover.md`](broll-cover.md) | A-roll on track 0 + B-roll on track 1 with `audio_index=-1` |
| [`beat-grid-cuts.md`](beat-grid-cuts.md) | Frame-aligned cuts to BPM, with continuous music underneath |
| [`smash-to-title.md`](smash-to-title.md) | Smash cut into silent title card with stinger sound effect |
| [`accelerating-cross-cut.md`](accelerating-cross-cut.md) | Variable-duration alternating clips for rising tension |
| [`whip-pan-blur.md`](whip-pan-blur.md) | qtblend rect animation + box_blur for synthesized whip transition |
| [`long-dissolve.md`](long-dissolve.md) | Extended luma transition for passage-of-time feel |
| [`audio-duck.md`](audio-duck.md) | Volume keyframes triggered by speech timing |

## Pattern shared across recipes

Most recipes follow this skeleton:

```xml
<mlt>
  <profile .../>
  <!-- producers (one per source) -->
  <!-- one playlist per track -->
  <tractor>
    <multitrack>
      <!-- tracks in z-order, bottom to top -->
    </multitrack>
    <!-- filters with track="N" for per-track work -->
    <!-- transitions wiring two tracks -->
  </tractor>
</mlt>
```

The recipes vary in:
- How many tracks
- Whether audio is split from video onto separate tracks
- Which transitions wire which track pairs
- Where filters land (per-entry vs per-track vs project-wide)

## Building larger compositions

Recipes are designed to compose. The `formats/youtube-longform.md` archetype, for example, is a `broll-cover` recipe + a `music-bed` primitive + chapter cards + an end card. When you author a non-trivial edit, expect to combine 2–5 recipes.
