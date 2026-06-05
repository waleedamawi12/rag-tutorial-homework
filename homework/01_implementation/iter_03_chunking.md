# Iter 03: Chunking — отчёт

Ориентир: [app/chunker.py](../../app/chunker.py), [tests/test_chunking.py](../../tests/test_chunking.py)

## Что сделано

- Нарезка по абзацам в `app/chunker.py` (max 400 символов, overlap 50).
- Длинные абзацы режутся жёстко с overlap из конца предыдущего фрагмента.
- Метаданные каждого чанка: `chunk_id = "{doc_id}_{i}"`, `doc_id`, `name`, `text`.
- `tests/test_chunking.py` — 5 тестов.

## Файлы

- [`app/chunker.py`](../../app/chunker.py)
- [`tests/test_chunking.py`](../../tests/test_chunking.py)
- `data/processed/chunks.jsonl` (генерируется)

## Команда проверки

```bash
uv run pytest tests/test_chunking.py -v
```

## Результат

Все тесты chunking green, `chunks.jsonl` создан и содержит чанки с `doc_id`.
На корпусе 1100 рецептов получается ~1700+ чанков.

Дальше: [iter_04_index.md](iter_04_index.md)
