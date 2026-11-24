"""Behavioural tests for the embedding cache in analysis/embeddings/embeddings.py."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from types import ModuleType, SimpleNamespace
import sys

import pytest


def _stub_google_genai() -> None:
    """Tests never call Gemini, so stub google-genai rather than install it."""
    try:
        import google.genai  # noqa: F401
    except ImportError:
        errors = ModuleType("google.genai.errors")
        errors.ServerError = type("ServerError", (Exception,), {})
        errors.ClientError = type("ClientError", (Exception,), {})
        genai = ModuleType("google.genai")
        genai.errors = errors
        genai.Client = object
        google = sys.modules.setdefault("google", ModuleType("google"))
        google.genai = genai
        sys.modules.update({"google.genai": genai, "google.genai.errors": errors})


_stub_google_genai()
SPEC = spec_from_file_location("embeddings", Path(__file__).parents[1] / "analysis/embeddings/embeddings.py")
embeddings = module_from_spec(SPEC)
sys.modules[SPEC.name] = embeddings
SPEC.loader.exec_module(embeddings)


def write(path: Path, title: str, description: str, body: str) -> Path:
    path.write_text(f"---\ntitle: {title}\ndescription: {description}\n---\n\n{body}\n", encoding="utf-8")
    return path


def test_hash_tracks_embedded_text_not_metadata(tmp_path):
    path = tmp_path / "post.md"
    base = embeddings.content_hash(write(path, "Title", "Old summary", "Body text."))

    assert embeddings.content_hash(write(path, "Title", "New summary", "Body text.")) == base
    comments = "Body text.\n\n## Comments\n\nNice post!"
    assert embeddings.content_hash(write(path, "Title", "Old summary", comments)) == base
    assert embeddings.content_hash(write(path, "New title", "Old summary", "Body text.")) != base
    assert embeddings.content_hash(write(path, "Title", "Old summary", "Edited body.")) != base


def test_hash_changes_with_embedding_input_version(tmp_path, monkeypatch):
    path = write(tmp_path / "post.md", "Title", "Summary", "Body text.")
    before = embeddings.content_hash(path)
    monkeypatch.setattr(embeddings, "EMBEDDING_INPUT_VERSION", "next-version")
    assert embeddings.content_hash(path) != before


def test_cached_vectors_need_matching_hash_and_contract_version():
    current = embeddings.CACHE_HASH_VERSION
    assert embeddings.is_current(("abc", current), "abc")
    assert not embeddings.is_current(None, "abc")
    assert not embeddings.is_current(("abc", None), "abc")
    assert not embeddings.is_current(("abc", "2026-01-01-old-contract"), "abc")
    assert not embeddings.is_current(("old", current), "abc")


class FakeModels:
    def __init__(self, per_call: int = 1):
        self.contents: list[str] = []
        self.per_call = per_call

    def embed_content(self, model, contents, config):
        self.contents.append(contents)
        vector = SimpleNamespace(values=[float(len(contents))])
        return SimpleNamespace(embeddings=[vector] * self.per_call)


def test_each_document_is_embedded_in_its_own_request():
    client = SimpleNamespace(models=FakeModels())
    assert embeddings._embed_call(client, ["a", "bbb"]) == [[1.0], [3.0]]
    assert client.models.contents == ["a", "bbb"]


def test_a_response_with_several_vectors_is_rejected():
    client = SimpleNamespace(models=FakeModels(per_call=2))
    with pytest.raises(RuntimeError, match="Expected one embedding"):
        embeddings._embed_call(client, ["a"])
