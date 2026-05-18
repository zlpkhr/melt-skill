# Source: https://www.mltframework.org/docs/propertyanimation/

# MLT Property Animation (Keyframes)

## Overview

Property animation lets property values change over time using keyframes. Introduced in v0.9.0.

## Keyframe String Grammar

### Basic Syntax
```
position|operator=value; position|operator=value
```

### Interpolation Operators

| Operator | Behavior | Description |
|----------|----------|-------------|
| `\|=` | Discrete | No interpolation between keyframes |
| `=` | Linear | Linear interpolation (default) |
| `~=` | Spline | Smooth Catmull-Rom curve interpolation |

### Time Specification

- **Frame numbers**: integers (`0`, `50`, `100`)
- **Clock strings**: clock format
- **Timecode strings**: timecode format
- **Negative values**: relative to end (`-7:00`, `-1`)

## Supported Property Types

- String (discrete only)
- Integer
- Floating point
- `mlt_rect` (intended to replace legacy `mlt_geometry`)

## Example

```
0|=50; 50|=100; 100=200; 200~=60; -7:00~=180; -2:00~=100; -1=220
```

Combines discrete, linear, and spline keyframes within a single animation curve.

## Caveats

- Not all service parameters support animation
- `mlt_geometry` is deprecated/removed in MLT 7 — use `mlt_rect` instead
