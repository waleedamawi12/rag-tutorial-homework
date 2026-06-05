# Iter 02: Ingestion — отчёт

Ориентир: [scripts/ingest.py](../../scripts/ingest.py)

## Что сделано

- Скрипт `scripts/ingest.py` читает `data/raw/datasets.json`, нормализует пробелы и переносы строк, добавляет метаданные (`doc_id`, `name`, `source_file`).
- Результат: `data/processed/documents.jsonl` — по строке на документ.

## Файлы

- [`scripts/ingest.py`](../../scripts/ingest.py)
- `data/processed/documents.jsonl` (генерируется)

## Команда проверки

```bash
uv run python scripts/ingest.py
wc -l data/processed/documents.jsonl
# 1100 строк
```

## Результат

Создан `documents.jsonl` с 1100 строками — количество совпадает с числом записей в `datasets.json`.

Дальше: [iter_03_chunking.md](iter_03_chunking.md)
