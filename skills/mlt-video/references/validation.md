# Validation

Two layers, both run by `scripts/validate_mlt.py`:

## Layer 1 — DTD validation

Checks the XML conforms to MLT XML v7.0.0 grammar.

```bash
xmllint --noout --dtdvalid assets/mlt-xml.dtd project.mlt
```

Catches:
- Wrong element name (typos)
- Missing required attributes (e.g., `frame_rate_num` on `<profile>`, `length` on `<blank>`)
- Disallowed children (e.g., `<filter>` directly under `<mlt>` without a containing producer/tractor)
- Duplicate `id` attributes within the document
- Bad `IDREF` (an attribute like `producer` on `<entry>` pointing to no `id`)

DTD validation is fast (~50ms) and catches the most common structural mistakes before melt ever touches the file.

## Layer 2 — semantic validation

The DTD can't validate things that depend on the document's contents. The bundled Python validator adds:

- **Resource paths exist**: every `<property name="resource">` that points to a file (avformat, qimage, etc.) is checked for existence on disk.
- **Absolute paths**: warns on relative paths since they resolve against melt's CWD, not the XML file's directory.
- **`a_track != b_track` on transitions**: identical track indices error out at render time.
- **Producer ID references**: `<entry producer="X"/>` and `<track producer="X"/>` resolve to defined IDs.
- **Keyframe string syntax**: when a property value looks like an animated keyframe string (`0=...; -1=...`), verify each keyframe parses cleanly.
- **Duplicate IDs**: across the document.

What it does *not* check (out of scope):
- Frame counts vs source file actual duration. Use `scripts/probe_clip.sh` to verify before authoring.
- Property values valid for the specific service. Use `melt -query <type>=<name>` to confirm.
- Profile/codec compatibility. The renderer will surface these.

## Running the validator

```bash
scripts/validate_mlt.py project.mlt                # full check; exit 1 on errors
scripts/validate_mlt.py project.mlt --skip-dtd     # skip DTD layer
scripts/validate_mlt.py project.mlt --warn-only    # always exit 0; print issues
```

Use `--warn-only` in scripts that should attempt to render even if validation finds non-fatal issues.

## When to run

**Always** before `melt`. The validator runs in well under a second; debugging a melt failure for a typo can take minutes.

The bundled `scripts/render.sh` runs the validator with `--warn-only` before invoking melt.

## Adding more checks

The validator is intentionally conservative. If you find a class of bug that the validator should catch — e.g., a specific service property that's always misconfigured — add it to `scripts/validate_mlt.py`. Patterns to follow:

1. Parse the XML once into an `ElementTree`.
2. Walk the relevant elements (`root.iter("transition")`, etc.).
3. Use `errors.append(...)` for blockers, `warnings.append(...)` for advisories.
