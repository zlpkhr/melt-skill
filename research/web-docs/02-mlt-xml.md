# Source: https://www.mltframework.org/docs/mltxml/

# MLT XML Documentation Reference

## Overview

MLT XML is the serialization format for MLT. It mirrors the internal API structure and enables hand-authoring of multimedia compositions.

## Root Element: `<mlt>`

The document root. Contains all producers, playlists, tractors, filters, transitions.

```xml
<mlt>
  <producer id="producer0">
    <property name="resource">clip1.dv</property>
  </producer>
</mlt>
```

---

## `<producer>`

Generates frames. Three types exist: basic (file-based), playlist-style, multitrack-style.

**Attributes:**
- `id` (required for refs)
- `in` (optional)
- `out` (optional)
- `mlt_service` (optional): service type (e.g., "colour", "pango")

**Important:** Avoid specifying in/out on basic producers; define them in playlists/entries instead.

```xml
<producer id="producer0">
  <property name="resource">clip1.dv</property>
  <property name="audio_track">1</property>
</producer>
```

---

## `<playlist>`

Sequential media arrangement on a single track.

**Attributes:** `id` (required for refs)

**Content:** `<entry>`, `<blank>`, nested `<producer>`

```xml
<playlist id="playlist0">
  <entry producer="producer0" in="0" out="2999"/>
  <entry producer="producer1" in="0" out="999"/>
  <blank length="1000"/>
</playlist>
```

Notes:
- In/out points are absolute positions in the referenced producer
- The same producer can be referenced multiple times
- Last producer in the document is default for playback
- Regions need not be contiguous

---

## `<entry>`

References a producer within a playlist.

**Attributes:**
- `producer` (required): producer id
- `in` (optional): start frame in producer
- `out` (optional): end frame in producer

```xml
<entry producer="clip1" in="100" out="149"/>
```

---

## `<blank>`

Silent/transparent frames (gap).

**Attributes:** `length` (required, frames)

```xml
<blank length="1000"/>
```

---

## `<tractor>`

Arranges multiple tracks with filters/transitions.

**Attributes:** `id` (optional), `in` (optional), `out` (optional)

**Content:** `<multitrack>`, `<filter>`, `<transition>`

```xml
<tractor id="tractor0">
  <multitrack>
    <track producer="playlist0"/>
    <track producer="playlist1"/>
  </multitrack>
</tractor>
```

Notes:
- Filters/transitions are passive during seeking
- Internally, seeks target producers, not filters
- Tractors can nest

---

## `<multitrack>`

Holds parallel tracks inside a tractor.

**Attributes:** `id` (optional)

**Content:** `<track>` elements

Track priority: bottom track has highest priority by default; upper tracks overlay. (Note: separate framework docs say "higher-numbered track takes precedence" — both are consistent depending on whether "bottom" refers to document order or track index.)

```xml
<multitrack>
  <track producer="playlist0"/>
  <track producer="playlist1"/>
</multitrack>
```

---

## `<track>`

References a producer/playlist as a track.

**Attributes:** `producer` (required)

```xml
<track producer="playlist0"/>
```

---

## `<filter>`

Applies an effect.

**Attributes:**
- `mlt_service` (as attribute, optional but typical)

**Required properties:**
- `mlt_service`: filter type
- `track` (optional): track index; omitted = global

```xml
<filter>
  <property name="track">0</property>
  <property name="mlt_service">greyscale</property>
</filter>
```

Shorthand:
```xml
<filter mlt_service="greyscale" track="0"/>
```

---

## `<transition>`

Blends/merges two tracks over a region.

**Attributes:** `id`, `in`, `out`, `mlt_service`

**Required properties:**
- `mlt_service`: type ("luma", "mix", "composite", "qtblend", ...)
- `a_track`: source track index
- `b_track`: overlay track index

**Service-specific properties:**
- `luma`: greyscale bitmap wipe; omitted bitmap = dissolve; `reverse="1"` inverts
- `mix`: audio mixing; `start` and `end` for gain interpolation

```xml
<transition id="transition0" in="50" out="74">
  <property name="a_track">0</property>
  <property name="b_track">1</property>
  <property name="mlt_service">luma</property>
  <property name="reverse">1</property>
</transition>
```

---

## `<property>`

Key-value config parameter.

**Attributes:**
- `name` (required)
- `value` (optional, alternative to text content)

**Value syntax options:**

1. Text content:
```xml
<property name="resource">clip1.dv</property>
```

2. Attribute:
```xml
<property name="resource" value="clip1.dv"/>
```

3. On parent element:
```xml
<filter mlt_service="greyscale" track="0"/>
```

4. CDATA for embedded XML:
```xml
<property name="resource"><![CDATA[ <svg>...</svg> ]]></property>
```

5. Inline embedded XML:
```xml
<property name="resource"><svg>...</svg></property>
```

**Common property names:**
- `resource`: file path or embedded data
- `mlt_service`: service identifier
- `track`: track index (filters)
- `in`/`out`: frame edit points
- `audio_track`: audio stream selection
- `reverse`: reverse direction (transitions)
- `start`/`end`: transition parameter ranges

---

## Composition Patterns

### Basic Producer
```xml
<mlt>
  <producer id="clip1">
    <property name="resource">media.dv</property>
  </producer>
</mlt>
```

### Single-Track Playlist
```xml
<mlt>
  <producer id="clip1">
    <property name="resource">clip1.dv</property>
  </producer>
  <playlist id="track1">
    <entry producer="clip1" in="0" out="999"/>
  </playlist>
</mlt>
```

### Multitrack with Effects
```xml
<mlt>
  <producer id="clip1">
    <property name="resource">clip1.dv</property>
  </producer>
  <playlist id="playlist0">
    <entry producer="clip1"/>
  </playlist>
  <tractor>
    <multitrack>
      <track producer="playlist0"/>
    </multitrack>
    <filter mlt_service="greyscale"/>
  </tractor>
</mlt>
```

### Hierarchical (Abbreviated)
```xml
<mlt>
  <multitrack>
    <playlist>
      <producer>
        <property name="resource">clip1.dv</property>
      </producer>
    </playlist>
  </multitrack>
</mlt>
```

---

## Key Authoring Rules

1. Create producer elements for each unique media clip
2. Define playlists for each track with in/out edit points
3. Build multitrack container and add filters/transitions
4. Apply global filters via wrapper tractor if needed

## Frame References

- All in/out positions are absolute frame numbers relative to the producer
- Regions within clips need not be contiguous
- Duplication, reversing, and gaps are valid
