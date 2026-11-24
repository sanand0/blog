#!/usr/bin/env -S uv run --script
"""Publish public mistakes into an archive page and matching weekly TIL posts."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

import til_sections
from til_sections import ManagedSectionError, week_ending

TIL_HEADING = "Mistakes I made"
SITE_URL = "https://www.s-anand.net/blog/mistakes-i-made/"
ROW_RE = re.compile(
    r"^- (?P<day>\d{1,2} \S+ \d{4})\. (?P<tags>(?:#\S+\s+)*)(?P<body>.+)$"
)


class ParseError(ValueError):
    """Raised when a dated source row cannot be parsed safely."""


@dataclass(frozen=True)
class Mistake:
    day: date
    public: bool
    tags: tuple[str, ...]
    claim: str
    correction: str


@dataclass(frozen=True)
class SyncResult:
    written: int
    til_changed: int
    public_mistakes: int
    skipped_weeks: int
    kept: list[str]


def parse_mistakes(markdown: str) -> list[Mistake]:
    """Parse date, leading tags, and the text on either side of #FIX."""
    mistakes: list[Mistake] = []
    for line_no, line in enumerate(til_sections.without_html_comments(markdown, ParseError).splitlines(), 1):
        if not (match := ROW_RE.match(line)):
            continue
        try:
            day = datetime.strptime(match["day"], "%d %b %Y").date()  # noqa: DTZ007
        except ValueError as error:
            raise ParseError(
                f"line {line_no}: invalid date {match['day']}: {error}"
            ) from error

        tags = tuple(tag[1:] for tag in match["tags"].split())
        visibility = {tag.upper() for tag in tags} & {"PUBLIC", "PRIVATE"}
        if len(visibility) != 1:
            raise ParseError(f"line {line_no}: expected #PUBLIC or #PRIVATE: {line}")

        claim, marker, correction = match["body"].partition(" #FIX ")
        if not marker or not claim.strip() or not correction.strip():
            raise ParseError(f"line {line_no}: expected text #FIX text: {line}")
        mistakes.append(
            Mistake(
                day=day,
                public="PUBLIC" in visibility,
                tags=tuple(
                    tag for tag in tags if tag.upper() not in {"PUBLIC", "PRIVATE"}
                ),
                claim=claim.strip(),
                correction=correction.strip(),
            )
        )
    return mistakes


def public_by_week(items: list[Mistake]) -> dict[date, list[Mistake]]:
    """Group public mistakes by TIL week, newest first within each week."""
    grouped: dict[date, list[Mistake]] = {}
    for item in items:
        if item.public:
            grouped.setdefault(week_ending(item.day), []).append(item)
    for values in grouped.values():
        values.sort(key=lambda item: item.day, reverse=True)
    return grouped


def render_entry(item: Mistake) -> str:
    """Render source wording, correction, then source tags."""
    lines = [f"- {item.claim}\\", f"  **Correction**: {item.correction}"]
    if item.tags:
        lines[-1] += "\\"
        lines.append(f"  **{' · '.join(item.tags)}**")
    return "\n".join(lines)


def render_page(items: list[Mistake]) -> str:
    """Render the complete public mistakes archive."""
    grouped = public_by_week(items)
    parts = [
        "---",
        "title: Mistakes I made",
        "description: What I got wrong, and what I should say instead. This excludes opinions, predictions, harmless approximations, and debatable claims.",
        "tags: [fact-checks, corrections]",
        "---",
    ]
    for sunday in sorted(grouped, reverse=True):
        parts.extend(
            [
                "",
                f"## Week ending {sunday:%d %b %Y} {{#week-ending-{sunday:%Y-%m-%d}}}",
                "",
                *(render_entry(item) for item in grouped[sunday]),
            ]
        )
    return "\n".join(parts) + "\n"


def replace_til_section(content: str, block: str | None) -> str:
    """Replace/remove the managed Mistakes I made Markdown section, wherever it appears."""
    return til_sections.replace_section(content, TIL_HEADING, block)


def sync(source: Path, page: Path, posts_dir: Path) -> SyncResult:
    """Plan all outputs, validate them, then write only byte-different files."""
    items = parse_mistakes(source.read_text(encoding="utf-8"))
    grouped = public_by_week(items)
    result = til_sections.sync(
        page,
        render_page(items),
        posts_dir,
        TIL_HEADING,
        SITE_URL,
        {sunday: [render_entry(item) for item in values] for sunday, values in grouped.items()},
        [render_entry(item) for item in items],
    )
    return SyncResult(
        written=result.written,
        til_changed=result.til_changed,
        public_mistakes=sum(len(values) for values in grouped.values()),
        skipped_weeks=result.skipped_weeks,
        kept=result.kept,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source", type=Path, default=Path.home() / "Dropbox/notes/mistakes-i-made.md"
    )
    parser.add_argument("--page", type=Path, default=Path("pages/mistakes-i-made.md"))
    parser.add_argument("--posts-dir", type=Path, default=Path("posts"))
    args = parser.parse_args()
    try:
        result = sync(args.source, args.page, args.posts_dir)
    except (ParseError, ManagedSectionError) as error:
        print(f"WARNING: {error}\nNo files written.", file=sys.stderr)
        return 1
    print(
        f"mistakes: {result.public_mistakes} public; {result.written} files written "
        f"({result.til_changed} TIL); {result.skipped_weeks} weeks without TIL posts"
    )
    return til_sections.report_kept(result.kept)


if __name__ == "__main__":
    raise SystemExit(main())
