"""Shared helpers for generated sections inside weekly Things I Learned posts.

`questions.py` and `mistakes.py` each own one `## <heading>` section in every matching
`posts/YYYY/things-i-learned-DD-mon-YYYY.md`. A section looks like:

    ## Mistakes I made

    [Week ending 22 Nov 2026](https://.../mistakes-i-made/#week-ending-2026-11-22)

    - Generated entry, one or more lines with no blank line\
      **Correction**: ...

      ![](hand-added image or paragraph, after a blank line)

    - Next generated entry

Sync regenerates the entries and re-attaches hand-added content (anything after a blank line
inside an entry) to the same entry, matched by its first line, or by similarity if it was reworded.
If hand-added content can't be placed safely, that post is left unchanged and reported.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path
import difflib
import re
import sys

COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
HEADING_RE = re.compile(r"(?m)^#{1,6}[ \t]+(?P<title>.+?)[ \t]*$")
TIL_RE = re.compile(r"^things-i-learned-(?P<day>\d{2}-[a-z]{3}-\d{4})\.md$")
SIMILAR = 0.6  # minimum difflib ratio to treat a reworded entry as the same entry
FRONT_MATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)


class ManagedSectionError(ValueError):
    """Raised when a managed section cannot be updated without losing content."""


@dataclass(frozen=True)
class SyncResult:
    written: int
    page_changed: bool
    til_changed: int
    skipped_weeks: int
    kept: list[str] = field(default_factory=list)  # "path: reason" for posts left unchanged


@dataclass(frozen=True)
class Entry:
    text: str  # generated lines: from "- " up to the first blank line
    extra: str  # hand-added lines after that blank line, up to the next entry ("" if none)

    @property
    def first_line(self) -> str:
        return self.text.split("\n", 1)[0]


def without_html_comments(markdown: str, error: type[ValueError]) -> str:
    """Remove HTML comments while preserving line numbers for diagnostics."""
    if markdown.count("<!--") != markdown.count("-->"):
        raise error("unbalanced HTML comment markers")
    return COMMENT_RE.sub(lambda match: "\n" * match.group(0).count("\n"), markdown)


def week_ending(day: date) -> date:
    """Return the TIL Sunday covering the preceding Sunday-through-Saturday week."""
    return day + timedelta(days=7 - ((day.weekday() + 1) % 7))


def til_posts(posts_dir: Path) -> dict[date, Path]:
    """Map each TIL Sunday to its post path."""
    posts: dict[date, Path] = {}
    for path in posts_dir.glob("*/things-i-learned-*.md"):
        if match := TIL_RE.match(path.name):
            posts[datetime.strptime(match["day"], "%d-%b-%Y").date()] = path  # noqa: DTZ007
    return posts


def find_section(content: str, heading: str) -> tuple[int, int] | None:
    """Return the [start, end) span of the heading's section, up to the next heading."""
    headings = list(HEADING_RE.finditer(content))
    targets = [
        index
        for index, match in enumerate(headings)
        if re.sub(r"[ \t]+#+[ \t]*$", "", match["title"]).strip().casefold() == heading.casefold()
    ]
    if len(targets) > 1:
        raise ManagedSectionError(f"found {len(targets)} '{heading}' headings")
    if not targets:
        return None
    index = targets[0]
    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
    return headings[index].start(), end


def replace_section(content: str, heading: str, block: str | None) -> str:
    """Replace/remove the heading's Markdown section wherever it appears, or append it."""
    span = find_section(content, heading)
    if span is None:
        if block is None:
            return content
        separator = "" if content.endswith("\n\n") else "\n" if content.endswith("\n") else "\n\n"
        return f"{content}{separator}{block.rstrip()}\n"

    start, end = span
    start -= start > 0 and content[start - 1] == "\n"
    before = content[:start]
    if block is None:
        return before + ("\n" if end < len(content) and before.endswith("\n") else "") + content[end:]
    separator = "" if before.endswith("\n\n") else "\n" if before.endswith("\n") else "\n\n"
    replacement = separator + (f"{block.rstrip()}\n\n" if end < len(content) else f"{block.rstrip()}\n")
    return before + replacement + content[end:]


def parse_entries(section: str) -> tuple[list[str], list[Entry]]:
    """Split a section into its preamble lines (heading, link) and its entries."""
    lines = section.rstrip("\n").split("\n")
    first = next((i for i, line in enumerate(lines) if line.startswith("- ")), len(lines))
    starts = [i for i in range(first, len(lines)) if lines[i].startswith("- ")] + [len(lines)]
    entries = []
    for begin, stop in zip(starts, starts[1:]):
        chunk = lines[begin:stop]
        blank = chunk.index("") if "" in chunk else len(chunk)
        entries.append(Entry("\n".join(chunk[:blank]), "\n".join(chunk[blank:]).strip("\n")))
    return lines[:first], entries


def similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def best_match(line: str, candidates: list[str]) -> int | None:
    """Index of the candidate most similar to line, if similar enough."""
    scores = [similarity(line, candidate) for candidate in candidates]
    best = max(range(len(scores)), key=scores.__getitem__, default=None)
    return best if best is not None and scores[best] >= SIMILAR else None


def join_entries(entries: list[Entry]) -> str:
    """Join entries, separating an entry that has hand-added content with a blank line."""
    parts = []
    for entry in entries:
        parts.append(f"{entry.text}\n\n{entry.extra}\n" if entry.extra else entry.text)
    return "\n".join(parts)


def plan_entries(
    current: str, heading: str, new: list[str], known: list[str]
) -> tuple[list[Entry] | None, list[str]]:
    """Attach the existing section's hand-added content to the new entries.

    `known` is every entry first line the source can generate (any week, public or private), so an
    unmatched existing entry can be told apart from one written by hand. Returns (entries, problems);
    entries is None if hand-added content would be lost.
    """
    span = find_section(current, heading)
    entries = [Entry(text, "") for text in new]
    if span is None:
        return entries, []
    old_preamble, old_entries = parse_entries(current[span[0] : span[1]])
    problems = []
    extra_lines = [line for line in old_preamble[1:] if line.strip() and not line.startswith("[Week ending ")]
    if extra_lines:
        problems.append(f"hand-added text before the entries: {extra_lines[0][:80]}")
    firsts = [entry.first_line for entry in entries]
    taken: set[int] = set()
    for old in old_entries:
        index = firsts.index(old.first_line) if old.first_line in firsts else None
        if index is None or index in taken:
            free = [i for i in range(len(firsts)) if i not in taken]
            match = best_match(old.first_line, [firsts[i] for i in free])
            index = free[match] if match is not None else None
        if index is not None:
            taken.add(index)
            if old.extra:
                entries[index] = Entry(entries[index].text, old.extra)
        elif old.extra:
            problems.append(f"hand-added content under an entry that is gone: {old.first_line[:80]}")
        elif old.first_line not in known and best_match(old.first_line, known) is None:
            problems.append(f"entry not in the source (hand-written?): {old.first_line[:80]}")
    return (None if problems else entries), problems


def render_block(heading: str, site_url: str, sunday: date, entries: list[Entry]) -> str:
    """Render one TIL section linking to the archive page's matching week."""
    link = f"{site_url}#week-ending-{sunday:%Y-%m-%d}"
    return "\n".join([f"## {heading}", "", f"[Week ending {sunday:%d %b %Y}]({link})", "", join_entries(entries)])


def keep_front_matter(path: Path, generated: str) -> str:
    """Keep the existing page's front matter (e.g. summarize.py's tags) over the default."""
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    old, new = FRONT_MATTER_RE.match(existing), FRONT_MATTER_RE.match(generated)
    if not old or not new:
        return generated
    return old.group(0) + generated[new.end() :]


def sync(
    page: Path,
    page_content: str,
    posts_dir: Path,
    heading: str,
    site_url: str,
    entries_by_week: dict[date, list[str]],
    known: list[str],
) -> SyncResult:
    """Write the archive page and every TIL section that can be updated without losing hand edits."""
    posts = til_posts(posts_dir)
    planned: list[tuple[Path, str]] = [(page, keep_front_matter(page, page_content))]
    known_firsts = sorted({entry.split("\n", 1)[0] for entry in known})
    kept: list[str] = []
    for sunday, path in sorted(posts.items()):
        current = path.read_text(encoding="utf-8")
        entries, problems = plan_entries(current, heading, entries_by_week.get(sunday, []), known_firsts)
        if entries is None:
            kept.extend(f"{path}: {problem}" for problem in problems)
            continue
        block = render_block(heading, site_url, sunday, entries) if entries else None
        planned.append((path, replace_section(current, heading, block)))

    changed = [
        (path, desired)
        for path, desired in planned
        if not path.exists() or path.read_text(encoding="utf-8") != desired
    ]
    for path, desired in changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(desired, encoding="utf-8")
    return SyncResult(
        written=len(changed),
        page_changed=any(path == page for path, _ in changed),
        til_changed=sum(path != page for path, _ in changed),
        skipped_weeks=len(set(entries_by_week) - set(posts)),
        kept=kept,
    )


def report_kept(kept: list[str]) -> int:
    """Print posts left unchanged to protect hand edits. Return the exit code."""
    if not kept:
        return 0
    print(
        "WARNING: left these TIL sections unchanged to protect hand edits. "
        "Move or remove the content, then rerun:\n" + "\n".join(f"  {line}" for line in kept),
        file=sys.stderr,
    )
    return 1
