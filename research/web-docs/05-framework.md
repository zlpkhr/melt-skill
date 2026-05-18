# Source: https://www.mltframework.org/docs/framework/

# MLT Framework Architecture

## Core Model

Producer-consumer pattern: a producer produces MLT Frame objects and a consumer consumes them.

## Service Hierarchy

- **Producers**: generate frames (files, streams, generators)
- **Filters**: modify frames (1:1 input/output)
- **Transitions**: blend concurrent frames across tracks
- **Consumers**: accept frames for output

All services extend a common base providing properties.

## Frame Lifecycle (lazy)

1. Consumer requests a frame
2. Request propagates backward through the service chain
3. Producer generates frame data at current position
4. Filters intercept via image/audio stacks, registering processing callbacks
5. Consumer retrieves rendered results

Image and audio aren't extracted until the get methods are invoked, deferring expensive operations.

## Multitrack Architecture

- **Multitrack**: holds parallel tracks
- **Field**: container for transitions and cross-track filters
- **Tractor**: orchestrates frame pulling, applies field processing, selects output via track priority

Track priority rule: when overlapping without explicit transitions, "the higher numbered track takes precedence over the lower numbered track."

## Seeking & Optimization

Repeated seeks (e.g., transitions on same source) degrade realtime performance. `mlt_producer_optimise()` determines the maximum number of overlapping instances and creates clones to minimize redundant seeks.

## Compositional Shortcuts

- **Playlists**: sequence single-track clips with optional attached filters
- **Mix operations**: implicit transitions; automatically create tractors/fields
