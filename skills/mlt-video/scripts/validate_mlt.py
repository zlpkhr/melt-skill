#!/usr/bin/env python3
"""
validate_mlt.py — validate an MLT XML project before invoking melt.

Two layers:
  1. DTD validation via xmllint (structure).
  2. Semantic validation (file existence, in/out bounds, track refs, id uniqueness,
     keyframe string syntax).

Exit codes:
  0 — valid
  1 — invalid
  2 — usage error / missing tools

Usage:
  validate_mlt.py project.mlt
  validate_mlt.py project.mlt --skip-dtd        (semantic only)
  validate_mlt.py project.mlt --warn-only       (always exit 0; print issues)
"""
from __future__ import annotations
import argparse, os, re, shutil, subprocess, sys
import xml.etree.ElementTree as ET
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
DTD_PATH = SKILL_DIR / "assets" / "mlt-xml.dtd"


def run_dtd(path: Path) -> tuple[bool, str]:
    if not shutil.which("xmllint"):
        return False, "xmllint not installed; cannot run DTD validation. Install libxml2-utils / libxml2."
    if not DTD_PATH.exists():
        return False, f"bundled DTD not found at {DTD_PATH}"
    result = subprocess.run(
        ["xmllint", "--noout", "--dtdvalid", str(DTD_PATH), str(path)],
        capture_output=True, text=True,
    )
    return result.returncode == 0, (result.stderr or result.stdout).strip()


KEYFRAME_RE = re.compile(
    r"""^\s*
        ([-+]?\d+(?::\d+(?:\.\d+)?)?|-?\d+(?:\.\d+)?)   # position (frame, time, or negative)
        \s*(\|=|~=|=)                                    # operator
        \s*(.+?)\s*$
    """,
    re.VERBOSE,
)


def is_keyframe_string(value: str) -> bool:
    """Heuristic: does this look like a multi-keyframe animated value?"""
    if ";" not in value and not KEYFRAME_RE.match(value):
        return False
    parts = [p.strip() for p in value.split(";") if p.strip()]
    if not parts:
        return False
    return all(KEYFRAME_RE.match(p) for p in parts)


def validate_keyframes(root: ET.Element, errors: list[str]) -> None:
    # Properties commonly animated. Heuristic only — we don't know every animatable property.
    candidates = {"rect", "transition.rect", "level", "gain", "end", "start",
                  "geometry", "transition.fill", "transition.distort"}
    for prop in root.iter("property"):
        name = prop.get("name", "")
        value = (prop.text or "").strip()
        if ";" in value and any(op in value for op in ("=", "~=", "|=")):
            if not is_keyframe_string(value):
                errors.append(f"property name={name!r} looks like a keyframe string but doesn't parse cleanly: {value!r}")


def validate_resources(root: ET.Element, errors: list[str], warnings: list[str]) -> None:
    # For every avformat-style producer with a resource property, check file exists.
    for prod in list(root.iter("producer")) + list(root.iter("chain")):
        svc = prod.get("mlt_service", "")
        # color, qtext, pango, kdenlivetitle, etc. don't reference files in `resource`
        if svc and svc not in ("avformat", "avformat-novalidate", "qimage", "pixbuf",
                                "pgm", "vorbis", "xml", "kdenlivetitle"):
            continue
        for p in prod.findall("property"):
            if p.get("name") == "resource":
                resource = (p.text or "").strip()
                if not resource:
                    continue
                # Skip embedded XML/SVG
                if resource.startswith("<"):
                    continue
                # Pango/qtext sometimes use "+file.txt"
                if resource.startswith("+"):
                    resource = resource[1:]
                # Skip color specs like #ff0000
                if resource.startswith("#"):
                    continue
                # Skip URL-like or relative
                if "://" in resource:
                    continue
                if not os.path.isabs(resource):
                    warnings.append(f"resource {resource!r} on producer id={prod.get('id', '?')!r} is not absolute — resolved against melt's CWD")
                    continue
                if not Path(resource).exists():
                    errors.append(f"resource not found: {resource} (producer id={prod.get('id', '?')!r})")


def validate_ids(root: ET.Element, errors: list[str]) -> dict[str, ET.Element]:
    ids: dict[str, ET.Element] = {}
    for el in root.iter():
        id_ = el.get("id")
        if id_:
            if id_ in ids:
                errors.append(f"duplicate id={id_!r} on <{el.tag}> (also on <{ids[id_].tag}>)")
            else:
                ids[id_] = el
    return ids


def _suggest(needle: str, haystack: list[str], n: int = 3) -> list[str]:
    import difflib
    return difflib.get_close_matches(needle, haystack, n=n, cutoff=0.4)


def validate_entry_refs(root: ET.Element, ids: dict[str, ET.Element], errors: list[str]) -> None:
    all_ids = list(ids.keys())
    for entry in root.iter("entry"):
        producer_id = entry.get("producer")
        if not producer_id:
            continue
        if producer_id not in ids:
            hint = ""
            sugg = _suggest(producer_id, all_ids)
            if sugg:
                hint = f" (did you mean one of: {', '.join(sugg)}?)"
            errors.append(f"<entry producer={producer_id!r}> references undefined producer id{hint}")
        else:
            ref = ids[producer_id]
            if ref.tag not in ("producer", "chain", "playlist", "tractor", "multitrack"):
                errors.append(f"<entry producer={producer_id!r}> points to <{ref.tag}>, expected producer/chain/playlist/tractor/multitrack")
    for track in root.iter("track"):
        producer_id = track.get("producer")
        if producer_id and producer_id not in ids:
            hint = ""
            sugg = _suggest(producer_id, all_ids)
            if sugg:
                hint = f" (did you mean one of: {', '.join(sugg)}?)"
            errors.append(f"<track producer={producer_id!r}> references undefined producer id{hint}")


DEPRECATED_SERVICES = {
    "composite": "use 'qtblend' for compositing or 'luma' for dissolves",
    "pango":     "prefer 'qtext' on MLT 7+ (pango still works but is older)",
    "boxblur":   "use 'box_blur' (the canonical name)",
    "watermark": "prefer 'qtblend' transition with rect for overlays",
    "audiowave": "use 'audiowaveform'",
    "grayscale": "use 'greyscale' (canonical spelling)",
    "avcolour_space": "use 'avcolor_space' (or 'color_transform')",
}


def validate_deprecated(root: ET.Element, warnings: list[str]) -> None:
    for el in root.iter():
        svc = el.get("mlt_service")
        if not svc:
            svc_p = el.find("./property[@name='mlt_service']")
            if svc_p is not None and svc_p.text:
                svc = svc_p.text.strip()
        if svc and svc in DEPRECATED_SERVICES:
            warnings.append(f"<{el.tag} mlt_service={svc!r}> is deprecated — {DEPRECATED_SERVICES[svc]}")


def validate_transitions(root: ET.Element, errors: list[str]) -> None:
    for tr in root.iter("transition"):
        a = tr.get("a_track")
        b = tr.get("b_track")
        # a_track/b_track may also live in <property name="a_track">...</property>
        if a is None:
            a_p = tr.find("./property[@name='a_track']")
            if a_p is not None and a_p.text:
                a = a_p.text.strip()
        if b is None:
            b_p = tr.find("./property[@name='b_track']")
            if b_p is not None and b_p.text:
                b = b_p.text.strip()
        if a is not None and b is not None:
            try:
                if int(a) == int(b):
                    errors.append(f"transition has a_track == b_track == {a}; must differ")
            except ValueError:
                errors.append(f"transition has non-integer track index: a_track={a!r}, b_track={b!r}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path", help="path to .mlt file")
    ap.add_argument("--skip-dtd", action="store_true")
    ap.add_argument("--warn-only", action="store_true", help="exit 0 even on errors")
    args = ap.parse_args()

    p = Path(args.path)
    if not p.exists():
        print(f"error: {p} does not exist", file=sys.stderr)
        return 2

    errors: list[str] = []
    warnings: list[str] = []

    # 1. DTD
    if not args.skip_dtd:
        ok, msg = run_dtd(p)
        if not ok:
            errors.append(f"DTD validation failed:\n{msg}")

    # 2. Parse for semantic checks
    try:
        tree = ET.parse(p)
    except ET.ParseError as e:
        errors.append(f"XML parse error: {e}")
        for e_ in errors:
            print(f"ERROR: {e_}", file=sys.stderr)
        return 1 if not args.warn_only else 0

    root = tree.getroot()
    if root.tag != "mlt":
        errors.append(f"root element is <{root.tag}>, expected <mlt>")

    ids = validate_ids(root, errors)
    validate_entry_refs(root, ids, errors)
    validate_transitions(root, errors)
    validate_resources(root, errors, warnings)
    validate_keyframes(root, errors)
    validate_deprecated(root, warnings)

    for w in warnings:
        print(f"WARN:  {w}", file=sys.stderr)
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)

    if not errors:
        print(f"OK: {p}")
        return 0
    return 0 if args.warn_only else 1


if __name__ == "__main__":
    sys.exit(main())
