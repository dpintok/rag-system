import sys

sys.path.insert(0, "src")

import pytest

from rag.chunking import chunk_document, chunk_text
from rag.ingest import Document


def test_empty_text_returns_no_chunks():
    assert chunk_text("") == []


def test_short_text_single_chunk():
    assert chunk_text("Hello world", chunk_size=100, overlap=20) == ["Hello world"]


def test_long_text_is_split():
    text = "\n\n".join(f"Paragraph {i} " + "x" * 100 for i in range(20))
    chunks = chunk_text(text, chunk_size=500, overlap=100)
    assert len(chunks) > 1
    assert all(len(c) <= 500 for c in chunks)


def test_oversized_paragraph_hard_split():
    text = "a" * 2000
    chunks = chunk_text(text, chunk_size=500, overlap=100)
    assert all(len(c) <= 500 for c in chunks)


def test_overlap_must_be_smaller_than_chunk_size():
    with pytest.raises(ValueError):
        chunk_text("hello", chunk_size=100, overlap=100)


def test_chunk_document_ids_and_sources():
    doc = Document(source="manual.pdf", text="\n\n".join("p" * 300 for _ in range(5)))
    chunks = chunk_document(doc, chunk_size=400, overlap=50)
    assert chunks[0].chunk_id == "manual.pdf::0"
    assert all(c.source == "manual.pdf" for c in chunks)
    assert [c.index for c in chunks] == list(range(len(chunks)))
