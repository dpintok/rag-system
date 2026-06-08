"""Answer generation with Claude, grounded in retrieved chunks with citations."""
from dataclasses import dataclass, field

import anthropic

from .vectorstore import SearchResult

SYSTEM_PROMPT = """You are a precise assistant that answers questions using ONLY the \
provided document excerpts.

Rules:
- Base every claim on the excerpts. If the answer is not in them, say so explicitly.
- Cite sources inline using [n], where n is the excerpt number.
- Answer in the same language as the question.
- Be concise and factual."""


def _format_context(results: list[SearchResult]) -> str:
    blocks = []
    for i, r in enumerate(results, start=1):
        blocks.append(f"[{i}] (source: {r.source})\n{r.text}")
    return "\n\n---\n\n".join(blocks)


@dataclass
class Answer:
    text: str
    sources: list[SearchResult] = field(default_factory=list)


class Generator:
    def __init__(self, api_key: str, model: str = "claude-sonnet-4-6"):
        self._client = anthropic.Anthropic(api_key=api_key)
        self.model = model

    def answer(
        self,
        question: str,
        results: list[SearchResult],
        history: list[dict] | None = None,
    ) -> Answer:
        """Generate a grounded answer. `history` enables multi-turn chat."""
        context = _format_context(results)
        user_message = (
            f"Document excerpts:\n\n{context}\n\n"
            f"Question: {question}"
        )
        messages = list(history or [])
        messages.append({"role": "user", "content": user_message})

        response = self._client.messages.create(
            model=self.model,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=messages,
        )
        return Answer(text=response.content[0].text, sources=results)
