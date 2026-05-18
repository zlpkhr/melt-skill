# MLT XML Grammar

This file documents every element and attribute from the MLT XML DTD (v7.0.0), with examples for each. The DTD itself is bundled at `assets/mlt-xml.dtd` for offline validation.

## Document structure

```xml
<?xml version="1.0" encoding="utf-8"?>
<mlt LC_NUMERIC="C" version="7.38.0" root="" profile="atsc_1080p_30">
  <profile .../>             <!-- optional, overrides default -->
  <producer id="...">.../</producer>
  <playlist id="...">.../</playlist>
  <tractor id="...">.../</tractor>
  <consumer mlt_service="avformat" .../>   <!-- optional -->
</mlt>
```

A document is one `<mlt>` root containing any number of producers, playlists, tractors, multitracks, chains, and at most one consumer. The element marked as default for playback is the last top-level producer/playlist/tractor unless `<mlt producer="...">` names one explicitly.

---

## `<mlt>` (root)

Top-level container.

| Attribute | Type | Notes |
|---|---|---|
| `LC_NUMERIC` | CDATA | Numeric locale (use `"C"` to ensure `.` as decimal separator) |
| `version` | CDATA | MLT version string, informational |
| `root` | CDATA | Document root path; resolves relative resources |
| `profile` | CDATA | Profile name (overrides command-line `-profile`) |
| `title` | CDATA | Informational |
| `producer` | IDREF | Default producer to play; if absent, last top-level item |

Children: `profile`, `producer`, `playlist`, `tractor`, `multitrack`, `consumer`, `chain`.

---

## `<profile>` (optional, embedded)

When present, defines the project profile inline instead of relying on `mlt_profile` or `-profile`.

| Attribute | Required | Notes |
|---|---|---|
| `name` | no | Profile identifier |
| `description` | no | Human-readable |
| `width` | **yes** | Pixels |
| `height` | **yes** | Pixels |
| `frame_rate_num` | **yes** | Numerator of fps |
| `frame_rate_den` | **yes** | Denominator of fps |
| `progressive` | **yes** | `0` interlaced, `1` progressive |
| `sample_aspect_num` | **yes** | Pixel aspect numerator |
| `sample_aspect_den` | **yes** | Pixel aspect denominator |
| `display_aspect_num` | no | Display aspect numerator |
| `display_aspect_den` | no | Display aspect denominator |
| `colorspace` | no | E.g., `709`, `601` |

Example (1080p30):

```xml
<profile description="1080p30" width="1920" height="1080"
         frame_rate_num="30" frame_rate_den="1" progressive="1"
         sample_aspect_num="1" sample_aspect_den="1"
         display_aspect_num="16" display_aspect_den="9"
         colorspace="709"/>
```

---

## `<producer>`

A source of frames: file, color, image, generator. The fundamental input.

| Attribute | Notes |
|---|---|
| `id` | Unique within document, referenced by `<entry producer="...">` |
| `in` | First frame to expose. **Prefer setting on the entry, not the producer.** |
| `out` | Last frame to expose (inclusive). **Prefer on the entry.** |
| `title` | Informational |
| `mlt_service` | The producer plugin: `avformat`, `qimage`, `pango`, `qtext`, `color`, `kdenlivetitle`, `timewarp`, `hold`, `noise`, `xml`, etc. If omitted, the loader auto-detects from the `resource` property. |

Children: `<property>`, `<properties>`, `<filter>` (attached filter).

The most common form:

```xml
<producer id="clip_a" mlt_service="avformat">
  <property name="resource">/abs/path/to/clip.mp4</property>
</producer>
```

A color background:

```xml
<producer id="black" mlt_service="color" out="119">
  <property name="resource">#000000</property>
</producer>
```

A Pango title:

```xml
<producer id="title1" mlt_service="pango" out="89">
  <property name="text">Episode 1</property>
  <property name="family">Sans</property>
  <property name="size">72</property>
  <property name="weight">700</property>
  <property name="fgcolour">#ffffffff</property>
  <property name="bgcolour">#00000000</property>
</producer>
```

A Qt-based title (preferred on MLT 7+):

```xml
<producer id="title2" mlt_service="qtext" out="89">
  <property name="text">Episode 1</property>
  <property name="family">Helvetica</property>
  <property name="size">96</property>
  <property name="fgcolour">#ffffffff</property>
  <property name="bgcolour">#00000000</property>
  <property name="pad">20</property>
  <property name="halign">center</property>
  <property name="valign">middle</property>
</producer>
```

A still image:

```xml
<producer id="img1" mlt_service="qimage" out="149">
  <property name="resource">/abs/path/to/photo.jpg</property>
  <property name="ttl">1</property>      <!-- frames per still in sequence -->
</producer>
```

---

## `<chain>` (MLT 7+)

A modern alternative to a producer that can have ordered `<link>` children that transform the source (e.g., timewarp). Treat as producer with extra steps; rarely needed for hand-authored XML.

| Attribute | Notes |
|---|---|
| `id` | |
| `in`/`out` | |
| `mlt_service` | Usually a producer plugin |

Children: `<property>`, `<properties>`, `<filter>`, `<link>`.

```xml
<chain id="slowmo" mlt_service="avformat">
  <property name="resource">/abs/path/to/clip.mp4</property>
  <link mlt_service="timewarp">
    <property name="speed">0.5</property>
  </link>
</chain>
```

## `<link>`

A transformation inside a `<chain>`. Same attribute shape as `<filter>` minus `track`.

---

## `<filter>`

An effect applied to a service. Lives inside the producer/chain it modifies, inside a `<tractor>` to apply globally, or as a child of `<entry>`.

| Attribute | Notes |
|---|---|
| `id` | |
| `in` | First frame the filter is active (default: producer in) |
| `out` | Last frame (default: producer out) |
| `mlt_service` | Filter name (`brightness`, `volume`, `affine`, `lift_gamma_gain`, …) |
| `track` | When inside a tractor: which track index to apply to. Omit for global. |

Children: `<property>`, `<properties>`.

```xml
<filter mlt_service="volume" in="0" out="90">
  <property name="gain">0</property>
  <property name="end">1.0</property>      <!-- ramps gain to 1.0 over the in..out range -->
</filter>
```

```xml
<filter mlt_service="affine" in="0" out="299">
  <property name="transition.rect">0%/0%:100%x100%;-1=20%/10%:60%x60%</property>
  <property name="transition.fill">0</property>
</filter>
```

---

## `<transition>`

Combines frames from two tracks. Lives inside a `<tractor>` (after the multitrack).

| Attribute | Notes |
|---|---|
| `id` | |
| `in` | First frame on the timeline |
| `out` | Last frame on the timeline (inclusive) |
| `mlt_service` | Transition name (`luma`, `mix`, `qtblend`, `affine`, `matte`, …) |
| `a_track` | Lower-numbered (usually background) track index |
| `b_track` | Higher-numbered (usually foreground) track index |

Children: `<property>`, `<properties>`.

Dissolve (luma without resource):

```xml
<transition mlt_service="luma" in="60" out="89" a_track="0" b_track="1"/>
```

Audio crossfade:

```xml
<transition mlt_service="mix" in="60" out="89" a_track="2" b_track="3">
  <property name="start">0</property>
  <property name="end">1</property>
</transition>
```

Modern composite (PiP):

```xml
<transition mlt_service="qtblend" in="0" out="299" a_track="0" b_track="1">
  <property name="rect">70%/5%:25%x25%:100</property>  <!-- pos:size:opacity -->
  <property name="distort">0</property>
</transition>
```

---

## `<playlist>`

A sequential, single-track timeline of entries and blanks.

| Attribute | Notes |
|---|---|
| `id` | |
| `in`/`out` | Restrict the playable range of the playlist |
| `title` | |

Children: `<property>` / `<properties>` (first), then any sequence of `<entry>`, `<blank>`, nested `<producer>`, `<playlist>`, `<tractor>`, `<multitrack>`, `<chain>`.

```xml
<playlist id="track_v0">
  <entry producer="clip_a" in="0" out="119"/>
  <blank length="30"/>
  <entry producer="clip_b" in="50" out="199"/>
</playlist>
```

---

## `<entry>`

Places a producer onto a playlist for a specific range.

| Attribute | Notes |
|---|---|
| `producer` | IDREF — the producer to insert |
| `in` | First frame of the producer to use (clip-relative) |
| `out` | Last frame of the producer to use (clip-relative, inclusive) |

Children: optional attached `<filter>` / `<transition>` / nested `<producer>` / `<playlist>` / `<tractor>` / `<multitrack>` / `<chain>`.

```xml
<entry producer="clip_a" in="0" out="119">
  <filter mlt_service="brightness">
    <property name="level">0.9</property>
  </filter>
</entry>
```

---

## `<blank>`

Gap (silence/transparency) on a playlist.

| Attribute | Notes |
|---|---|
| `length` | **Required.** Duration in frames. |

```xml
<blank length="30"/>
```

---

## `<tractor>`

Combines parallel tracks (via `<multitrack>`) with transitions and global filters.

| Attribute | Notes |
|---|---|
| `id` | |
| `in`/`out` | Trim the tractor's output |
| `title` | |

Children, in order: optional `<property>`/`<properties>`, then `<multitrack>` (or one-or-more inline `<track>`), then any number of `<filter>` and `<transition>` elements.

```xml
<tractor id="main">
  <multitrack>
    <track producer="track_v0"/>
    <track producer="track_v1"/>
    <track producer="track_audio"/>
  </multitrack>
  <transition mlt_service="luma" in="60" out="89" a_track="0" b_track="1"/>
  <filter mlt_service="brightness" track="0">
    <property name="level">1.05</property>
  </filter>
</tractor>
```

---

## `<multitrack>`

Holds parallel tracks inside a tractor.

| Attribute | Notes |
|---|---|
| `id` | |

Children: `<track>` elements (or nested `<producer>`/`<playlist>`/`<tractor>`/`<multitrack>`/`<chain>` for the abbreviated form).

```xml
<multitrack>
  <track producer="track_v0"/>
  <track producer="track_v1"/>
</multitrack>
```

---

## `<track>`

References a producer as a track inside a multitrack.

| Attribute | Notes |
|---|---|
| `producer` | IDREF |
| `hide` | `video`, `audio`, or `both`. Use `hide="video"` for an audio-only track, `hide="audio"` for video-only. |

```xml
<track producer="bgm" hide="video"/>
```

---

## `<consumer>` (optional in the XML)

Defines the output sink inside the XML. Equivalent to the `-consumer ...` command-line flag. Often omitted in favor of passing the consumer on the command line, which lets the same `.mlt` file render to different targets.

| Attribute | Notes |
|---|---|
| `id` | |
| `mlt_service` | `avformat`, `sdl2`, `xml`, `null`, `multi`, … |

Children: `<property>`, `<properties>`.

```xml
<consumer mlt_service="avformat" target="out.mp4">
  <property name="vcodec">libx264</property>
  <property name="acodec">aac</property>
  <property name="crf">20</property>
  <property name="preset">medium</property>
  <property name="pix_fmt">yuv420p</property>
  <property name="movflags">+faststart</property>
</consumer>
```

---

## `<property>` and `<properties>`

`<property name="...">value</property>` is the universal name/value mechanism on any service.

Three equivalent forms:

```xml
<property name="resource">clip.mp4</property>
<property name="resource" value="clip.mp4"/>
<producer mlt_service="avformat" resource="clip.mp4"/>   <!-- if the property is a DTD attribute -->
```

CDATA is supported for embedded XML (e.g., SVG inside a `pixbuf` producer):

```xml
<property name="resource"><![CDATA[
  <svg ...>...</svg>
]]></property>
```

`<properties name="X">` groups multiple `<property>` elements under a namespace `X.*`.

---

## Track priority and z-order

Inside a multitrack, **higher-numbered tracks are rendered on top of lower-numbered tracks** when there is no explicit transition wiring. Convention is:

- Track 0: background (often a black `colour:` producer)
- Track 1: main video
- Track 2+: overlays (title, logo, PiP, etc.)
- Last track(s): audio-only with `hide="video"`

A transition with `a_track=0 b_track=1` says "for the in..out range, combine track 0 (as A) with track 1 (as B) according to `mlt_service`." The default output is then routed through the highest-numbered untouched track.

---

## Validation

The grammar above is enforced by the DTD at `assets/mlt-xml.dtd`. Validate with:

```bash
xmllint --noout --dtdvalid assets/mlt-xml.dtd project.mlt
```

`scripts/validate_mlt.py` wraps this and adds semantic checks. Always run it before invoking `melt`.
