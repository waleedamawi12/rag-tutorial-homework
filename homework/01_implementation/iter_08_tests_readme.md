# Iter 08: Tests and README — отчёт

Ориентир: [tests/](../../tests/), [README.md](../../README.md)

## Что сделано

- `tests/test_chunking.py` — 5 тестов нарезки.
- `tests/test_retrieval.py` — 6 тестов retrieval + generator (с мини-индексом).
- `tests/test_generator.py` — дополнительный собственный тест: подсветка совпавших слов и порог MIN_SCORE.
- `README.md` обновлён под кулинарный корпус (demo-вопросы, рабочий запрос, отказ).

## Файлы

- [`tests/test_chunking.py`](../../tests/test_chunking.py)
- [`tests/test_retrieval.py`](../../tests/test_retrieval.py)
- [`tests/test_generator.py`](../../tests/test_generator.py)
- [`README.md`](../../README.md)

## Команда проверки

```bash
uv run pytest tests/ -v
```

## Результат

Все тесты зелёные (12+ штук). README позволяет запустить проект на чистой машине:
`uv sync → build_index → streamlit run`.

Дальше: вернуться в [homework/README.md](../README.md) и пройти финальный чек перед сдачей.
