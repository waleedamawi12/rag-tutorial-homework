"""Demo-ответ: top-k чанки -> текст + источники (без внешней LLM).

Дополнительно — функция `highlight_matches` для подсветки совпавших слов
запроса (используется в Streamlit UI).
"""

import html
import re

from app.config import TOP_K
from app.prompts import MIN_SCORE, REFUSAL_EMPTY_QUESTION, REFUSAL_NO_CONTEXT
from app.retriever import Retriever


def _tokenize(text: str) -> list[str]:
    """Простая токенизация: только буквенно-цифровые последовательности."""
    return re.findall(r"\w+", text.lower(), flags=re.UNICODE)


def highlight_matches(text: str, query: str) -> str:
    """Подсветить совпавшие слова запроса в тексте.

    Возвращает HTML-фрагмент: совпадения завёрнуты в <mark>. Используется в
    Streamlit с `unsafe_allow_html=True`. HTML-символы исходного текста
    экранируются, чтобы избежать инъекций.
    """
    tokens = {t for t in _tokenize(query) if len(t) >= 3}
    safe = html.escape(text)
    if not tokens:
        return safe

    pattern = re.compile(
        r"\b(" + "|".join(re.escape(t) for t in tokens) + r")\b",
        flags=re.IGNORECASE | re.UNICODE,
    )
    return pattern.sub(r"<mark>\1</mark>", safe)


def build_answer(hits: list[dict], min_score: float = MIN_SCORE) -> str:
    """Формирует ответ только из чанков с score >= min_score."""
    relevant = [h for h in hits if h["score"] >= min_score]
    if not relevant:
        return REFUSAL_NO_CONTEXT

    parts = ["На основании найденных фрагментов:"]
    for i, hit in enumerate(relevant, 1):
        parts.append(f"\n[{i}] {hit['name']}")
        parts.append(f"doc_id={hit['doc_id']}, score={hit['score']:.2f}")
        parts.append(hit["text"])
    return "\n".join(parts)


def format_sources(hits: list[dict]) -> list[dict]:
    return [
        {
            "doc_id": hit["doc_id"],
            "name": hit.get("name", ""),
            "text": hit["text"],
            "score": hit["score"],
        }
        for hit in hits
    ]


def ask(
    question: str,
    k: int = TOP_K,
    retriever: Retriever | None = None,
    min_score: float = MIN_SCORE,
) -> dict:
    """Вопрос -> ответ и список источников."""
    if not question.strip():
        return {"answer": REFUSAL_EMPTY_QUESTION, "sources": []}

    r = retriever or Retriever()
    hits = r.search(question.strip(), k=k)
    return {
        "answer": build_answer(hits, min_score=min_score),
        "sources": format_sources(hits),
    }
