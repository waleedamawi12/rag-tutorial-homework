"""Тесты demo-ответа и подсветки совпадений (свой дополнительный набор тестов)."""

import json
import pickle
from pathlib import Path

import pytest
import scipy.sparse
from sklearn.feature_extraction.text import TfidfVectorizer

from app.generator import ask, build_answer, highlight_matches
from app.prompts import REFUSAL_EMPTY_QUESTION, REFUSAL_NO_CONTEXT
from app.retriever import Retriever


@pytest.fixture
def mini_recipe_index(tmp_path: Path) -> dict[str, Path]:
    """Мини-индекс из двух кулинарных чанков."""
    chunks = [
        {
            "chunk_id": "10_0",
            "doc_id": "10",
            "name": "Борщ (классический)",
            "text": "Категория: Супы. Блюдо: борщ. Ингредиенты: свёкла, капуста, картофель.",
        },
        {
            "chunk_id": "20_0",
            "doc_id": "20",
            "name": "Брауни (шоколадный)",
            "text": "Категория: Десерты. Блюдо: брауни. Ингредиенты: шоколад, мука, яйца.",
        },
    ]
    chunks_path = tmp_path / "chunks.jsonl"
    with chunks_path.open("w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    texts = [c["text"] for c in chunks]
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(texts)

    vectorizer_path = tmp_path / "vectorizer.pkl"
    matrix_path = tmp_path / "matrix.npz"
    with vectorizer_path.open("wb") as f:
        pickle.dump(vectorizer, f)
    scipy.sparse.save_npz(matrix_path, matrix)

    return {
        "vectorizer_path": vectorizer_path,
        "matrix_path": matrix_path,
        "chunks_path": chunks_path,
    }


def test_ask_empty_question_returns_refusal(mini_recipe_index):
    result = ask("   ", retriever=Retriever(**mini_recipe_index))
    assert result["answer"] == REFUSAL_EMPTY_QUESTION
    assert result["sources"] == []


def test_ask_negative_query_refuses(mini_recipe_index):
    result = ask("починить смеситель", retriever=Retriever(**mini_recipe_index))
    assert result["answer"] == REFUSAL_NO_CONTEXT


def test_ask_positive_query_returns_borsch(mini_recipe_index):
    result = ask("борщ свёкла", retriever=Retriever(**mini_recipe_index))
    assert result["sources"]
    assert result["sources"][0]["doc_id"] == "10"
    assert "борщ" in result["answer"].lower()


def test_min_score_threshold_filters(mini_recipe_index):
    """MIN_SCORE отсекает слабые совпадения и приводит к отказу."""
    # Очень высокий порог делает фильтр строгим — даже совпадение по слову не пройдёт.
    result = ask(
        "борщ",
        retriever=Retriever(**mini_recipe_index),
        min_score=0.99,
    )
    assert result["answer"] == REFUSAL_NO_CONTEXT
    # Источники всё равно возвращаются — UI может их показать.
    assert result["sources"]


def test_highlight_matches_wraps_query_words():
    """Подсветка оборачивает слова запроса в <mark>."""
    text = "Категория: Супы. Блюдо: борщ. Ингредиенты: свёкла."
    out = highlight_matches(text, "БОРЩ свёкла")
    assert "<mark>борщ</mark>" in out
    assert "<mark>свёкла</mark>" in out
    # А слово, которого нет в запросе — без подсветки.
    assert "<mark>Супы</mark>" not in out


def test_highlight_matches_escapes_html():
    """HTML-инъекции экранируются."""
    out = highlight_matches("<script>alert(1)</script> борщ", "борщ")
    assert "<script>" not in out
    assert "&lt;script&gt;" in out
    assert "<mark>борщ</mark>" in out


def test_build_answer_includes_all_relevant(mini_recipe_index):
    """В ответ попадают все hits, прошедшие порог MIN_SCORE."""
    hits = [
        {"doc_id": "10", "name": "Борщ", "text": "ингредиенты борща", "score": 0.5},
        {"doc_id": "20", "name": "Брауни", "text": "ингредиенты брауни", "score": 0.4},
        {"doc_id": "30", "name": "Шум", "text": "нерелевант", "score": 0.01},
    ]
    answer = build_answer(hits, min_score=0.15)
    assert "Борщ" in answer
    assert "Брауни" in answer
    assert "Шум" not in answer
