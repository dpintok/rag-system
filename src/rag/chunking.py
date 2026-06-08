"""Split documents into overlapping chunks for embedding.

Strategy: split on paragraph boundaries first, then merge paragraphs
into chunks of ~chunk_size characters with overlap between chunks.
Paragraph-aware chunking keeps semantically related text together,
which improves retrieval quality versus fixed-size splits.
"""
from dataclasses import dataclass

from .ingest import Document


@dataclass
class Chunk:
    chunk_id: str
    source: str
    text: str
    index: int  # position within the source document


def _split_paragraphs(text: str) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n\n")]
    return [p for p in paragraphs if p]


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 150) -> list[str]:
    """Merge paragraphs into chunks of about `chunk_size` chars with overlap."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    paragraphs = _split_paragraphs(text)
    chunks: list[str] = []
    current = ""

    for paragraph in paragraphs:
        # Hard-split paragraphs that alone exceed chunk_size
        while len(paragraph) > chunk_size:
            if current:
                chunks.append(current)
                current = ""
            chunks.append(paragraph[:chunk_size])
            paragraph = paragraph[chunk_size - overlap :]

        candidate = f"{current}\n\n{paragraph}" if current else paragraph
        if len(candidate) <= chunk_size:
            current = candidate
        else:
            chunks.append(current)
            # carry overlap from the end of the previous chunk
            tail = current[-overlap:] if overlap else ""
            current = f"{tail}\n\n{paragraph}".strip()

    if current:
        chunks.append(current)
    return chunks


def chunk_document(doc: Document, chunk_size: int = 800, overlap: int = 150) -> list[Chunk]:
    texts = chunk_text(doc.text, chunk_size=chunk_size, overlap=overlap)
    return [
        Chunk(chunk_id=f"{doc.source}::{i}", source=doc.source, text=t, index=i)
        for i, t in enumerate(texts)
    ]
