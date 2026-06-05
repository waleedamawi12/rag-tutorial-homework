# Iter 01: Demo Data — отчёт

Ориентир: [scripts/prepare_datasets.py](../../scripts/prepare_datasets.py)

## Что сделано

- Написан генератор `scripts/prepare_datasets.py`: 6 категорий × 37 базовых блюд × ~10–13 вариаций × региональные адаптации.
- Сгенерирован корпус из **1100 уникальных рецептов** в `data/raw/datasets.json` (seed=42 для воспроизводимости).

## Файлы

- [`scripts/prepare_datasets.py`](../../scripts/prepare_datasets.py)
- [`data/raw/datasets.json`](../../data/raw/datasets.json)

## Команда проверки

```bash
uv run python scripts/prepare_datasets.py
uv run python -c "import json; d=json.load(open('data/raw/datasets.json', encoding='utf-8')); print(len(d['datasets']))"
# 1100
```

## Результат

JSON читается, внутри `datasets` — 1100 записей с полями `id`, `name`, `text`.

Дальше: [iter_02_ingestion.md](iter_02_ingestion.md)
