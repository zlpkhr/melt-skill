# Properties cheatsheet

The properties you'll hit on the most-used services, distilled. For exhaustive parameter lists run `melt -query <type>=<name>` (e.g., `melt -query filter=volume`).

## Producers

### `avformat` (video/audio file)
| Property | Purpose |
|---|---|
| `resource` | Absolute path |
| `audio_index` | Which audio stream (-1 to disable) |
| `video_index` | Which video stream (-1 to disable) |
| `force_aspect_ratio` | Override DAR |
| `force_fps` | Override fps reported by container |
| `seek_threshold` | Tunable; rarely needed |
| `noimagecache` | Disable image caching for video |

### `color` / `colour` (solid color)
| Property | Purpose |
|---|---|
| `resource` | Color spec: `#rgb`, `#rrggbb`, `#aarrggbb`, or named color (`red`, `black`) |
| `length` | Total frames (effectively, what `out` is one less than) |

### `qimage` (still image, Qt-backed)
| Property | Purpose |
|---|---|
| `resource` | Absolute path to image |
| `ttl` | Frames per still when used as image sequence |
| `aspect_ratio` | Force aspect ratio |

### `qtext` (title text, Qt-backed) — preferred over `pango` on MLT 7+
| Property | Purpose |
|---|---|
| `text` | The text content; supports `\n` |
| `family` | Font family (`Helvetica`, `Sans`, …) |
| `size` | Point size |
| `style` | `normal`, `italic`, `oblique` |
| `weight` | 100..900 |
| `fgcolour` | Foreground color `#aarrggbb` |
| `bgcolour` | Background color (use `#00000000` for transparent) |
| `olcolour` | Outline color |
| `outline` | Outline thickness (px) |
| `pad` | Padding around text |
| `halign` | `left`, `center`, `right` |
| `valign` | `top`, `middle`, `bottom` |
| `geometry` | Bounding rect (e.g., `10%/20%:80%x60%`) |

### `pango` (title text, Pango/Freetype) — supports Pango markup
| Property | Purpose |
|---|---|
| `text` | Text or `+filename.txt` to load from file |
| `family`, `size`, `weight`, `style` | Font |
| `fgcolour`, `bgcolour`, `olcolour` | Colors `#aarrggbb` |
| `pad` | Padding |
| `align` | 0=left, 1=center, 2=right |
| `markup` | Pango markup |

### `kdenlivetitle` (Kdenlive-format title XML)
| Property | Purpose |
|---|---|
| `resource` | Path to Kdenlive title XML |
| `length` | Frames |

### `timewarp` (speed change wrapper)
| Property | Purpose |
|---|---|
| `resource` | `speed:path` or just `path` |
| `speed` | Multiplier (0.5 = half speed = slow-motion; 2.0 = fast; negative = reverse) |
| `pitch` | `1` to preserve audio pitch (rubberband) |

### `hold` (still frame from video)
| Property | Purpose |
|---|---|
| `resource` | Path to a video |
| `frame` | Which frame to freeze |
| `length` | Output length |

### `noise` (test pattern)
| Property | Purpose |
|---|---|
| `length` | Frames |

## Filters

### `volume` (audio level)
| Property | Purpose |
|---|---|
| `gain` | Linear gain (1.0 = unity); or `level` for animated |
| `end` | Target gain at `out` for linear ramp |
| `level` | Animated keyframe string (preferred for fades) |
| `normalise` | 1 to normalize |

### `brightness`
| Property | Purpose |
|---|---|
| `level` | 1.0 = unchanged; accepts keyframes |
| `start`, `end` | Linear ramp endpoints |

### `lift_gamma_gain` (three-way color correction)
| Property | Purpose |
|---|---|
| `lift_r`, `lift_g`, `lift_b` | Shadows |
| `gamma_r`, `gamma_g`, `gamma_b` | Midtones |
| `gain_r`, `gain_g`, `gain_b` | Highlights |

### `affine` (geometric transform)
| Property | Purpose |
|---|---|
| `transition.rect` | Animated geometry (or just `rect` when used as a transition) |
| `transition.fill` | 1 to stretch to fill, 0 to letterbox |
| `transition.distort` | 1 to ignore aspect |
| `transition.halign`, `transition.valign` | Alignment |

### `freeze`
| Property | Purpose |
|---|---|
| `frame` | Which frame to freeze on |
| `freeze_before` | Hold the frozen frame before `frame` instead of after |
| `freeze_after` | Hold after instead of before |

### `qtext` filter (text overlay)
Same fields as `qtext` producer. Useful for burned-in dynamic text.

### `dynamictext`
| Property | Purpose |
|---|---|
| `argument` | Format string with `#timecode#`, `#frame#`, `#filename#`, `#smpte_df#` |
| `geometry`, `fgcolour`, `bgcolour`, family/size/etc | Same as qtext |

### `crop`
| Property | Purpose |
|---|---|
| `left`, `right`, `top`, `bottom` | Pixels to crop |
| `center` | 1 to keep centered |

### `rotate`
| Property | Purpose |
|---|---|
| `theta` | Degrees (accepts keyframes) |
| `cx`, `cy` | Rotation center |

### `box_blur`
| Property | Purpose |
|---|---|
| `hradius`, `vradius` | Blur radius (px) |
| `kernel` | Iterations |

### `luma` (filter form = wipe to next clip — used inside a track, rare)
Usually you want the `luma` transition, not the filter.

### `oldfilm` / `grain` / `vignette` / `sepia`
Stylistic effects. `oldfilm` has `delta`, `every`, `brightnessdelta_up`, `brightnessdelta_down`, `unevendevelop_up`, `unevendevelop_down`.

### `loudness` / `dynamic_loudness`
EBU R128 loudness normalization. `target_loudness` in LUFS (-23 for broadcast, -14 for streaming).

## Transitions

### `luma` (dissolve or bitmap wipe)
| Property | Purpose |
|---|---|
| `resource` | Path to greyscale bitmap (omit for plain dissolve) |
| `softness` | Edge softness (0..1) |
| `invert` | Invert the bitmap |
| `reverse` | Reverse direction |
| `progress` | Manual progress override (animated) |

### `mix` (audio crossfade)
| Property | Purpose |
|---|---|
| `start` | Initial gain ratio (0..1) |
| `end` | Final gain ratio (0..1) |
| `always_active` | 1 to keep mixing regardless of which side has audio |
| `combine` | 1 to add tracks instead of crossfade |

### `qtblend` (modern composite — preferred over deprecated `composite`)
| Property | Purpose |
|---|---|
| `rect` | Animated geometry `X/Y:WxH:opacity` |
| `distort` | 1 to ignore source aspect |
| `compositing` | Blend mode (0=Source Over, 1=Source In, etc.) |
| `rotation` | Degrees (accepts keyframes) |

### `affine` (animated geometric composite)
| Property | Purpose |
|---|---|
| `rect` | Animated geometry |
| `distort` | 1 to ignore aspect |
| `fill` | 1 to fill destination |
| `halign`, `valign` | Alignment |
| `luma` | Optional luma mask path for masked transitions |
| `progressive` | 1 for progressive rendering |

### `matte`
| Property | Purpose |
|---|---|
| One of the tracks is treated as the alpha for the other |

### `composite` (DEPRECATED — use `qtblend` or `affine`)

## Consumers

### `avformat`
See `melt-cli.md` for the full list. Most-used: `vcodec`, `acodec`, `crf`, `preset`, `pix_fmt`, `b`, `ab`, `f`, `movflags`.

### `sdl2`
| Property | Purpose |
|---|---|
| `progressive` | 1 for progressive playback |
| `rescale` | `none`, `nearest`, `bilinear`, `hyper` |
| `buffer` | Frames buffered ahead |
| `audio_buffer` | Audio buffer size |
| `volume` | Playback volume |

### `xml`
| Property | Purpose |
|---|---|
| `resource` | Output path (or `:` for stdout) |
| `no_meta` | Strip metadata |
