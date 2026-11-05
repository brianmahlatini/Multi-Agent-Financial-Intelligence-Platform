from dataclasses import dataclass


@dataclass(frozen=True)
class RetrievedDocument:
    title: str
    content: str
    source_url: str
    score: float


class InMemoryVectorStore:
    """Small RAG boundary for demos; replace with pgvector or a managed vector DB in production."""

    def __init__(self) -> None:
        self._documents: list[RetrievedDocument] = []

    def index(self, documents: list[RetrievedDocument]) -> None:
        self._documents.extend(documents)

    def search(self, query: str, limit: int = 5) -> list[RetrievedDocument]:
        terms = set(query.lower().split())
        scored = []
        for document in self._documents:
            content_terms = set(document.content.lower().split())
            score = len(terms & content_terms) / max(len(terms), 1)
            scored.append(RetrievedDocument(document.title, document.content, document.source_url, score))
        return sorted(scored, key=lambda item: item.score, reverse=True)[:limit]
