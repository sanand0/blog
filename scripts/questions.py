#!/usr/bin/env -S uv run --script
"""Publish public questions into a page and matching weekly Things I Learned posts."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
import argparse
import re
import sys

import til_sections
from til_sections import ManagedSectionError, week_ending


TIL_HEADING = "Questions I was asked"
SITE_URL = "https://www.s-anand.net/blog/questions-i-am-asked/"
DATE_ROW_RE = re.compile(r"^- \d{1,2} \S+ \d{4}\. ")
ROW_RE = re.compile(
    r"^- (?P<day>\d{1,2} [A-Z][a-z]{2} \d{4})\. "
    r"(?P<speaker>.+?): #(?P<visibility>PUBLIC|PRIVATE) (?P<body>.+)$"
)
SPEAKER_RE = re.compile(r"^(?P<name>.+?)(?: \((?P<organization>[^()]*)\))?$")


class ParseError(ValueError):
    """Raised when a dated source row cannot be parsed safely."""


@dataclass(frozen=True)
class Question:
    day: date
    name: str
    organization: str | None
    visibility: str
    question: str
    answer: str | None
    status: str | None
    order: int
    line: int


@dataclass(frozen=True)
class SyncResult:
    written: int
    page_changed: bool
    til_changed: int
    public_questions: int
    skipped_weeks: int
    kept: list[str]


def parse_questions(markdown: str) -> list[Question]:
    """Parse all dated question rows outside HTML comments; reject malformed dated rows."""
    questions: list[Question] = []
    errors: list[str] = []
    for line_no, line in enumerate(til_sections.without_html_comments(markdown, ParseError).splitlines(), 1):
        if not DATE_ROW_RE.match(line):
            continue
        match = ROW_RE.match(line)
        if not match:
            errors.append(f"line {line_no}: cannot parse dated row: {line}")
            continue
        speaker = SPEAKER_RE.match(match["speaker"])
        if not speaker:
            errors.append(f"line {line_no}: cannot parse speaker: {match['speaker']}")
            continue
        try:
            day = datetime.strptime(match["day"], "%d %b %Y").date()
        except ValueError as error:
            errors.append(f"line {line_no}: invalid date {match['day']}: {error}")
            continue

        body = match["body"].strip()
        answer: str | None = None
        status: str | None = None
        if " #ANS " in body:
            question, answer = body.split(" #ANS ", 1)
            status = "ANS"
        else:
            failed = re.match(r"^(?P<question>.*?)(?: #FAIL(?: (?P<answer>.*))?)$", body)
            if failed:
                question = failed["question"]
                answer = failed["answer"] or None
                status = "FAIL"
            else:
                question = body
        question = question.strip()
        answer = answer.strip() if answer else None
        if not question:
            errors.append(f"line {line_no}: empty question: {line}")
            continue
        questions.append(
            Question(
                day=day,
                name=speaker["name"].strip(),
                organization=(speaker["organization"] or "").strip() or None,
                visibility=match["visibility"],
                question=question,
                answer=answer,
                status=status,
                order=len(questions),
                line=line_no,
            )
        )
    if errors:
        raise ParseError("\n".join(errors))
    return questions


def public_by_week(items: list[Question]) -> dict[date, list[Question]]:
    """Group public questions by TIL week, newest first within each week."""
    grouped: dict[date, list[Question]] = {}
    for item in items:
        if item.visibility == "PUBLIC":
            grouped.setdefault(week_ending(item.day), []).append(item)
    for values in grouped.values():
        values.sort(key=lambda item: (-item.day.toordinal(), item.order))
    return grouped


def _qa_line(item: Question) -> str:
    if item.answer:
        return f"- **Question**: {item.question}\\\n  **Answer**: {item.answer}"
    return f"- **Question**: {item.question}"


def render_page(items: list[Question]) -> str:
    """Render the complete anonymized public archive. The layout renders the title as H1."""
    grouped = public_by_week(items)
    parts = [
        "---",
        "title: Questions I am asked",
        "description: Questions people ask me, and my answers.",
        "---",
        "",
        "Questions people ask me, with names, organizations, and exact dates removed.",
    ]
    for sunday in sorted(grouped, reverse=True):
        parts.extend(
            [
                "",
                f"## Week ending {sunday:%d %b %Y} {{#week-ending-{sunday:%Y-%m-%d}}}",
                "",
                *(_qa_line(item) for item in grouped[sunday]),
            ]
        )
    return "\n".join(parts) + "\n"


def replace_til_section(content: str, block: str | None) -> str:
    """Replace/remove the Questions I was asked Markdown section, wherever it appears."""
    return til_sections.replace_section(content, TIL_HEADING, block)


def sync(source: Path, page: Path, posts_dir: Path) -> SyncResult:
    """Plan all outputs, validate them, then write only byte-different files."""
    items = parse_questions(source.read_text(encoding="utf-8"))
    grouped = public_by_week(items)
    result = til_sections.sync(
        page,
        render_page(items),
        posts_dir,
        TIL_HEADING,
        SITE_URL,
        {sunday: [_qa_line(item) for item in values] for sunday, values in grouped.items()},
        [_qa_line(item) for item in items],
    )
    return SyncResult(
        written=result.written,
        page_changed=result.page_changed,
        til_changed=result.til_changed,
        public_questions=sum(len(values) for values in grouped.values()),
        skipped_weeks=result.skipped_weeks,
        kept=result.kept,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path.home() / "Dropbox/notes/questions-i-am-asked.md")
    parser.add_argument("--page", type=Path, default=Path("pages/questions-i-am-asked.md"))
    parser.add_argument("--posts-dir", type=Path, default=Path("posts"))
    args = parser.parse_args()
    try:
        result = sync(args.source, args.page, args.posts_dir)
    except ParseError as error:
        print(f"WARNING: parsing errors; no files written:\n{error}", file=sys.stderr)
        return 1
    except ManagedSectionError as error:
        print(f"WARNING: {error}\nNo files written.", file=sys.stderr)
        return 1
    print(
        f"questions: {result.public_questions} public; {result.written} files written "
        f"({result.til_changed} TIL); {result.skipped_weeks} weeks have no TIL post"
    )
    return til_sections.report_kept(result.kept)


if __name__ == "__main__":
    raise SystemExit(main())
