"""Canonical front matter for posts and pages that scripts write.

- Scalars are plain YAML, quoted only when YAML needs it. Datetimes are ISO 8601: `2026-06-07T00:00:00+00:00`.
- FLOW_KEYS (`tags`) are one-line flow lists: `tags: [llms, ai-agents]`.
- Other lists are block lists indented by two spaces: `categories:\\n  - til`.

Use `render()` for new files and `merge()` to update keys in an existing file without reformatting the rest.
"""

from __future__ import annotations

from datetime import date, datetime
import re
from typing import Any

import yaml

FLOW_KEYS = {"tags"}
FRONT_MATTER_RE = re.compile(r"\A---\n(?P<yaml>.*?\n)?---\n", re.DOTALL)
TOP_KEY_RE = re.compile(r"([A-Za-z_][\w-]*):")


class _Dumper(yaml.SafeDumper):
    def increase_indent(self, flow: bool = False, indentless: bool = False) -> None:
        return super().increase_indent(flow, False)


def _timestamp(dumper: yaml.SafeDumper, value: date) -> yaml.ScalarNode:
    return dumper.represent_scalar("tag:yaml.org,2002:timestamp", value.isoformat())


_Dumper.add_representer(datetime, _timestamp)
_Dumper.add_representer(date, _timestamp)


def render_field(key: str, value: Any) -> str:
    """Render one top-level key in the canonical style, ending with a newline."""
    return yaml.dump(
        {key: value},
        Dumper=_Dumper,
        sort_keys=False,
        allow_unicode=True,
        width=float("inf"),
        default_flow_style=None if key in FLOW_KEYS else False,
    )


def render(fields: dict[str, Any]) -> str:
    """Render a complete `---` front matter block."""
    return "---\n" + "".join(render_field(key, value) for key, value in fields.items()) + "---\n"


def blocks(front_matter_yaml: str) -> list[tuple[str | None, str]]:
    """Split front matter YAML into (key, text) blocks that concatenate back to the input.

    Each block holds a top-level key with its continuation lines. Text before the first key
    (e.g. a comment) has key None.
    """
    return [
        ((match[1] if (match := TOP_KEY_RE.match(block)) else None), block)
        for block in re.split(r"(?m)^(?=[A-Za-z_][\w-]*:)", front_matter_yaml)
        if block
    ]


def merge(text: str, fields: dict[str, Any]) -> str:
    """Set `fields` in a Markdown file's front matter, changing only keys whose values differ.

    Unchanged keys keep their exact text. Changed keys are re-rendered in place; new keys are appended.
    """
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return render(fields) + "\n" + text
    pending = dict(fields)
    out = []
    for key, block in blocks(match["yaml"] or ""):
        if key in pending:
            value = pending.pop(key)
            if yaml.safe_load(block) != {key: value}:
                block = render_field(key, value)
        out.append(block)
    out.extend(render_field(key, value) for key, value in pending.items())
    return "---\n" + "".join(out) + "---\n" + text[match.end() :]
