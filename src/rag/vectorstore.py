"""Persistent vector store backed by ChromaDB."""
from dataclasses import dataclass

import chromadb

from .chunking import Chunk


@dataclass
class SearchResult:
    chunk_id: str
    source: str
    text: str
    score: float  # cosine similarity, higher is better


class VectorStore:
    def __init__(self, persist_dir: str = ".chroma", collection_name: str = "documents"):
        self._client = chromadb.PersistentClient(path=persist_dir)
        self._collection = self._client.get_or_create_collection(
            name=collection_name, metadata={"hnsw:space": "cosine"}
        )

    def add(self, chunks: list[Chunk], embeddings: list[list[float]]) -> None:
        if not chunks:
            return
        self._collection.upsert(
            ids=[c.chunk_id for c in chunks],
            embeddings=embeddings,
            documents=[c.text for c in chunks],
            metadatas=[{"source": c.source, "index": c.index} for c in chunks],
        )

    def search(self, query_embedding: list[float], top_k: int = 5) -> list[SearchResult]:
        res = self._collection.query(query_embeddings=[query_embedding], n_results=top_k)
        results = []
        for i in range(len(res["ids"][0])):
            results.append(
                SearchResult(
                    chunk_id=res["ids"][0][i],
                    source=res["metadatas"][0][i]["source"],
                    text=res["documents"][0][i],
                    score=1.0 - res["distances"][0][i],  # cosine distance -> similarity
                )
            )
        return results

    def count(self) -> int:
        return self._collection.count()

    def reset(self) -> None:
        name = self._collection.name
        self._client.delete_collection(name)
        self._collection = self._client.get_or_create_collection(
            name=name, metadata={"hnsw:space": "cosine"}
        )
