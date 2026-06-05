# Iter 05: Retrieval — отчёт

Ориентир: [app/retriever.py](../../app/retriever.py), [scripts/check_retrieval.py](../../scripts/check_retrieval.py)

## Что сделано

- `app/retriever.Retriever` загружает vectorizer, matrix и chunks из `data/index/`.
- `Retriever.search(query, k)` векторизует запрос, считает cosine similarity и возвращает top-k результатов с полями `text`, `doc_id`, `name`, `score`.
- `scripts/check_retrieval.py` обновлён под кулинарные запросы.

## Файлы

- [`app/retriever.py`](../../app/retriever.py)
- [`scripts/check_retrieval.py`](../../scripts/check_retrieval.py)

## Команда проверки

```bash
uv run python scripts/check_retrieval.py
```

## Результат

Для релевантного запроса «борщ свёкла» score > 0.3, doc_id указывает на рецепт борща.
Для нерелевантного запроса «как починить смеситель» score близок к 0.

Дальше: [iter_06_demo_answer.md](iter_06_demo_answer.md)
