from pathlib import Path
from zipfile import ZipFile

import pytest

from build_prompt_dictionary import HEADER, build, collect, fragments


def test_fragments():
    body = """<!-- archived
```markdown
ignore
```
-->
<!-- shortcut: xone -->
```markdown
First line
## nested heading
Second line
```
<!-- shortcut: xref https://example.com/skill -->
"""
    assert fragments(body) == [
        ("xone", "First line\n## nested heading\nSecond line\n"),
        ("xref", "Read and apply https://example.com/skill"),
    ]
    with pytest.raises(ValueError, match="Missing shortcut"):
        fragments("```\nUnmarked\n```")


def test_missing_shortcut_warns_and_continues(tmp_path, capsys):
    (tmp_path / "a.md").write_text("---\ntitle: Draft\n---\n```\nSkipped\n```\n")
    (tmp_path / "b.md").write_text("---\nshortcut: xkeep\n---\n```\nIncluded\n```\n")
    assert collect(tmp_path) == {"xkeep": "Included"}
    assert "a.md has no shortcut field" in capsys.readouterr().err


def test_zip(tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    (source / "a.md").write_text("---\nshortcut: xalpha\n---\n```markdown\nHello\nworld!\n```\n")
    (source / "fragments.md").write_text("<!-- shortcut: xbeta -->\n```\nUnicode: café\t✓\n```\n")
    output = tmp_path / "gboard.zip"
    assert build(source, output) == {"xalpha": "Hello world!", "xbeta": "Unicode: café ✓"}
    with ZipFile(output) as archive:
        assert archive.namelist() == ["dictionary.txt"]
        assert archive.read("dictionary.txt").decode() == HEADER + "xalpha\tHello world!\ten-GB\t\nxbeta\tUnicode: café ✓\ten-GB\t\n"
        assert archive.testzip() is None
    (source / "fragments.md").write_text("<!-- shortcut: xalpha -->\n```\nDuplicate\n```\n")
    with pytest.raises(ValueError, match="duplicate"):
        collect(source)


def test_all_live_sources():
    entries = collect(Path(__file__).resolve().parents[1] / "pages/prompts")
    assert len(entries) >= 85
    assert entries["xnotice"].startswith("Scan my transcripts")
    assert "Do not automatically optimize" in entries["xpossible"]
    assert entries["xexpert"].endswith("/expert-lens/SKILL.md")
