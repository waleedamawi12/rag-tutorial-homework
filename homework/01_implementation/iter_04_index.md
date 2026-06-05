# Iter 04: TF-IDF Index — отчёт

Ориентир: [scripts/build_index.py](../../scripts/build_index.py)

## Что сделано

- Конвейер end-to-end: `ingest_run → chunk_run → fit TF-IDF → save`.
- Артефакты в `data/index/`: `vectorizer.pkl`, `matrix.npz`, `chunks.jsonl`.

## Файлы

- [`scripts/build_index.py`](../../scripts/build_index.py)
- `data/index/vectorizer.pkl`, `matrix.npz`, `chunks.jsonl` (генерируются)

## Команда проверки

```bash
uv run python scripts/build_index.py
ls data/index/
# vectorizer.pkl  matrix.npz  chunks.jsonl
```

## Результат

Три файла индекса в `data/index/`, в консоли видны размеры:
`Документов: 1100, чанков: 1700+, матрица: (1700+, N признаков)`.

Дальше: [iter_05_retrieval.md](iter_05_retrieval.md)
