# Source: https://www.mltframework.org/plugins/PluginsTransitions/

# MLT Transition Plugins

| Name | Type | Description |
|------|------|-------------|
| affine | Video | Transform |
| composite | Video | Composite (DEPRECATED — prefer qtblend) |
| luma | Video | Wipe / dissolve |
| matte | Video | Matte |
| mix | Audio | Mix |
| qtblend | Video | Composite and transform (modern compositing transition) |
| frei0r.cairoblend | Video | Cairo blending |
| frei0r.addition | Video | Addition blend |
| frei0r.alphaover | Video | Alpha compositing overlay |
| frei0r.burn | Video | Burn blend |
| frei0r.darken | Video | Darken blend |
| frei0r.difference | Video | Difference blend |
| frei0r.dodge | Video | Dodge blend |
| frei0r.lighten | Video | Lighten blend |
| frei0r.multiply | Video | Multiply blend |
| frei0r.overlay | Video | Overlay blend |
| frei0r.screen | Video | Screen blend |
| movit.mix | Video (GLSL) | Dissolve (GPU) |
| movit.overlay | Video (GLSL) | Overlay (GPU) |
| vqm | Analysis | Video Quality Measurement |

## Key transitions to know

- **luma** — wipes and dissolves. Without a resource bitmap, performs a simple dissolve. With a greyscale resource it wipes following the luminance map.
- **qtblend** — the modern compositing transition. Use this for PiP, scale-and-position, blend modes. Replaces deprecated `composite`.
- **mix** — audio mixing between two audio tracks. Uses `start`/`end` for gain interpolation.
- **affine** — geometric transform transition (animated geometry strings).
- **matte** — uses one track as the matte for another.
