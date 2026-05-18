# Technique: beat edit (cut on the musical beat)

## What it is

Cut placements lock to the **musical downbeat** (or another consistent beat division), so the edit feels propelled by the music rather than music feeling pasted under the edit. Foundational for music videos, sports highlights, ads, and most modern social-platform shorts.

## When to use

- Music videos and lyric videos
- Highlight reels (sports, gameplay, travel)
- Trailers cut to a temp score's hits
- TikTok/Reels/Shorts where trending audio is the spine of the edit
- Any sequence where the audience should feel the edit "pulse"

## How editors think about this

Beat editing is the modern, music-driven version of Eisenstein's metric montage (`eisenstein/metric-montage.md`). In metric montage, the grid is arbitrary — chosen by the editor. In beat editing, the grid is *given* by the music. The discipline is the same: commit to the grid.

The pop-music substrate underneath modern editing — laid down by MTV in the 1980s and now universal (`modern/mtv_music_video_grammar.md`) — trained audiences to read beat-aligned cuts as competent and beat-drifted cuts as amateur. Even non-musical edits often benefit from a hidden beat structure imposed by background score.

The decision sequence is always: **music first, video second.** Pick the song, find the BPM, lay down the audio on a track that runs uninterrupted, then cut video to the audio's grid. Trying to reverse the order — laying down video and pasting music under it — produces edits where the music feels arbitrary.

Rhythm tiers vary by section:
- **Intros and bridges**: cut every 8 bars or hold a single shot for 16+ bars (slow)
- **Verses**: every 2 bars or every bar (medium)
- **Choruses**: every beat or every 2 beats (fast)
- **Drops**: every half-beat for 4–8 bars (max intensity)

Holding the same cadence across an entire song is monotonous regardless of how perfectly the cuts line up. The section-by-section tempo arc is most of what distinguishes a great music edit from a competent one.

Songs that aren't strictly metronomic (live recordings, swung tracks, classical, anything with tempo variation) require beat positions detected per-beat rather than computed as `N × frames_per_beat`. A few frames of drift becomes audible by bar 8 of a 120 BPM song.

## Practical application

- Choose the song first. Lay its full duration on a continuous audio-only track. Mute all video-source audio.
- Compute frames-per-beat: `(60 / BPM) × fps`. At 30 fps: 120 BPM = 15 frames/beat; 128 BPM ≈ 14 frames; 90 BPM = 20 frames; 174 BPM ≈ 10 frames.
- Plan tempo per section before placing cuts. Don't decide cadence shot-by-shot.
- For metronomic music, generate the grid from BPM math. For non-metronomic, dump beat times from a beat-detection tool and convert each to a frame position.
- For mixed-fps source footage in a single project, all your beat math happens in *project* frames, not source frames.

## Pitfalls

- **Cuts almost-on-the-beat** — a frame or two off, at 120+ BPM, is audibly wrong. Verify by listening with markers.
- **Uniform cadence for too long** — past ~16 bars at constant tempo, even great cuts feel monotonous. Vary by section.
- **Forgetting to mute source audio** — clip audio fights the music. Single most common mistake.
- **Treating fractional BPM as integer** — 120.5 BPM means cuts drift unless you recompute per-beat. For non-strict tempos, beat-detect rather than compute.
- **Music shorter than video** — trim the video. Stitching two passes of the song rarely sounds good.

## Source

- MTV music-video grammar (1981–present); industry practice rather than a single text
- Roy Thompson's *Grammar of the Edit* treats sound as a cut motivator (`thompson/sound-as-cut-motivator.md`)
- Eisenstein's *Film Form* — metric montage as the theoretical ancestor

## See also

- `eisenstein/metric-montage.md` — fixed-cadence editing without music
- `modern/mtv_music_video_grammar.md` — the substrate underneath this technique
- `thompson/sound-as-cut-motivator.md` — sound as a first-class cut driver
- `../recipes/beat-grid-cuts.md` — implementation: BPM → frame grid → entries
- `../formats/music-video.md` — full archetype using beat editing
- `../scripts/bpm_to_frames.py` — beat-grid generator
