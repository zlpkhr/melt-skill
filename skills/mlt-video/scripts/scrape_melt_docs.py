#!/usr/bin/env python3
"""
scrape_melt_docs.py — regenerate references/data/*.json from the local melt binary.

Runs `melt -query <type>` for producers, filters, transitions, consumers, profiles,
then `melt -query <type>=<name>` for each item to capture per-item parameters.
Output is normalized JSON suitable for the agent to look up parameters before
writing XML.

Run periodically or whenever the melt install changes. Output is committed
to references/data/.

Usage:
  scrape_melt_docs.py
  scrape_melt_docs.py --types producers,filters
  scrape_melt_docs.py --melt /custom/path/to/melt

Exit 0 on success.
"""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
DATA_DIR = SCRIPT_DIR.parent / "references" / "data"

TYPES = ["producers", "filters", "transitions", "consumers", "profiles", "links"]
TYPE_SINGULAR = {
    "producers": "producer",
    "filters": "filter",
    "transitions": "transition",
    "consumers": "consumer",
    "profiles": "profile",
    "links": "link",
}


def run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        print(f"warning: command {cmd!r} exited with code {result.returncode}", file=sys.stderr)
        if result.stderr:
            print(f"  stderr: {result.stderr.strip()}", file=sys.stderr)
    return result.stdout


def list_items(melt: str, kind: str) -> list[str]:
    out = run([melt, "-query", kind])
    items: list[str] = []
    for line in out.splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(line[2:].strip())
    return items


def query_item(melt: str, kind: str, name: str) -> dict:
    singular = TYPE_SINGULAR[kind]
    out = run([melt, "-query", f"{singular}={name}"])
    return parse_query(out)


PARAM_RE = re.compile(r"^\s+(\w[\w\-.]*)\s*:\s*(.+)$")


def parse_query(text: str) -> dict:
    """Best-effort parsing of `melt -query filter=...` YAML-ish output."""
    info: dict = {"raw": text}
    lines = text.splitlines()
    params: list[dict] = []
    cur: dict | None = None
    for line in lines:
        if not line.strip():
            continue
        if line.startswith("parameters:"):
            info["has_parameters"] = True
            continue
        # New param starts with "  - identifier:"
        m = re.match(r"^\s+-\s+identifier:\s*(.+)$", line)
        if m:
            if cur:
                params.append(cur)
            cur = {"identifier": m.group(1).strip()}
            continue
        m2 = PARAM_RE.match(line)
        if m2 and cur is not None:
            cur[m2.group(1)] = m2.group(2).strip()
            continue
        m3 = re.match(r"^(\w[\w\-.]*)\s*:\s*(.+)$", line)
        if m3 and cur is None:
            info[m3.group(1)] = m3.group(2).strip()
    if cur:
        params.append(cur)
    if params:
        info["parameters"] = params
    return info


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--melt", default="melt")
    ap.add_argument("--types", default=",".join(TYPES))
    ap.add_argument("--out", default=str(DATA_DIR))
    args = ap.parse_args()

    if not shutil.which(args.melt):
        print(f"error: melt binary not found: {args.melt}", file=sys.stderr)
        return 1

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    version_lines = run([args.melt, "--version"]).splitlines()
    version = version_lines[0] if version_lines else "unknown"

    types = [t.strip() for t in args.types.split(",") if t.strip()]
    summary = {"melt_version": version, "counts": {}}

    for kind in types:
        items = list_items(args.melt, kind)
        if not items:
            print(f"warning: no items found for {kind}; melt -query {kind} returned nothing", file=sys.stderr)
        print(f"{kind}: {len(items)} items")
        records = []
        for name in items:
            data = query_item(args.melt, kind, name)
            data["name"] = name
            records.append(data)
        (out_dir / f"{kind}.json").write_text(json.dumps(records, indent=2))
        summary["counts"][kind] = len(records)

    (out_dir / "_summary.json").write_text(json.dumps(summary, indent=2))
    print("wrote:", out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
