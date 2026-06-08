"""High-level RAG pipeline: index a folder, ask questions."""
from .chunking import chunk_document
from .config import Settings, get_settings
from .embeddings import Embedder
from .generator import Answer, Generator
from .ingest import load_directory
from .vectorstore import VectorStore


class RagPipeline:
    def __init__(self, settings: Settings | None = None):
        self.settings = settings or get_settings()
        self.embedder = Embedder(self.settings.embedding_model)
        self.store = VectorStore(self.settings.chroma_dir, self.settings.collection_name)
        self.generator = Generator(self.settings.anthropic_api_key, self.settings.claude_model)

    def index(self, directory: str) -> int:
        """Load, chunk, embed and store every document in `directory`.

        Returns the number of chunks indexed.
        """
        docs = load_directory(directory)
        total = 0
        for doc in docs:
            chunks = chunk_document(
                doc, self.settings.chunk_size, self.settings.chunk_overlap
            )
            if not chunks:
                continue
            embeddings = self.embedder.embed([c.text for c in chunks])
            self.store.add(chunks, embeddings)
            total += len(chunks)
        return total

    def ask(self, question: str, history: list[dict] | None = None) -> Answer:
        query_embedding = self.embedder.embed_one(question)
        results = self.store.search(query_embedding, top_k=self.settings.top_k)
        return self.generator.answer(question, results, history=history)
