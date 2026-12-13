#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6.0", "typer>=0.12"]
# ///
"""Export public prompts as a Gboard v2 personal dictionary ZIP."""
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from build_content import split_front_matter

HEADER = "# Gboard Dictionary version:2\n# Gboard Dictionary format:shortcut\tword\tlanguage_tag\tpos_tag\n"
TOKEN = re.compile(r"^<!--[\s\S]*?-->|^(`{3,}|~{3,})[^\n]*\n([\s\S]*?)^\1[ \t]*$", re.M)
MARKER = re.compile(r"<!-- shortcut: ([a-z][a-z0-9]*)(?: (https://\S+))? -->")


def fragments(body: str) -> list[tuple[str, str]]:
    """Read explicit markers before visible fences; ignore historical HTML comments."""
    entries, pending = [], None
    for match in TOKEN.finditer(body):
        if marker := MARKER.fullmatch(match[0]):
            if pending:
                raise ValueError(f"No fragment for {pending}")
            shortcut, url = marker.groups()
            if url:
                entries.append((shortcut, f"Read and apply {url}"))
            else:
                pending = shortcut
        elif match[1]:
            if not pending:
                raise ValueError(f"Missing shortcut before fragment: {match[2][:80]}")
            entries.append((pending, match[2]))
            pending = None
    if pending:
        raise ValueError(f"No fragment for {pending}")
    return entries


def collect(source: Path) -> dict[str, str]:
    """Collect all prompt pages and individually marked fragments."""
    entries = {}
    for path in sorted(source.glob("*.md")):
        if path.name == "_index.md":
            continue
        doc = split_front_matter(path.read_text(encoding="utf-8"))
        if path.stem == "fragments":
            pairs = fragments(doc.body)
        elif "shortcut" not in doc.front_matter:
            print(f"Warning: {path} has no shortcut field. Skipping it in the Gboard dictionary.", file=sys.stderr)
            continue
        else:
            shortcuts = doc.front_matter["shortcut"]
            if isinstance(shortcuts, str):
                shortcuts = [shortcuts]
            if url := doc.front_matter.get("shortcut_reference"):
                texts = [f"Read and apply {url}"]
            else:
                texts = [m[2] for m in TOKEN.finditer(doc.body) if m[1]]
            if len(shortcuts) != len(texts):
                raise ValueError(f"{path}: {len(shortcuts)} shortcuts for {len(texts)} prompts")
            pairs = zip(shortcuts, texts, strict=True)
        for key, value in pairs:
            if not re.fullmatch(r"[a-z][a-z0-9]*", key) or key in entries:
                raise ValueError(f"{path}: invalid or duplicate shortcut {key!r}")
            # Gboard v2 is TSV. Flatten line breaks/tabs without dropping prompt text.
            text = " ".join(value.split())
            if not text:
                raise ValueError(f"{path}: empty prompt {key}")
            entries[key] = text
    return entries


def build(source: Path, output: Path) -> dict[str, str]:
    entries = collect(source)
    data = HEADER + "".join(f"{key}\t{value}\ten-GB\t\n" for key, value in sorted(entries.items()))
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w") as archive:
        archive.writestr(ZipInfo("dictionary.txt"), data, compress_type=ZIP_DEFLATED)
    return entries


if __name__ == "__main__":
    entries = build(Path("pages/prompts"), Path("public/blog/prompts/gboard.zip"))
    print(f"Gboard dictionary: {len(entries)} shortcuts")
