# Iter 00: Scaffold — отчёт

Ориентир: [doc/tasklist.md](../../doc/tasklist.md)

## Что сделано

- Подготовлен каркас проекта: pyproject.toml, .gitignore, базовые папки.
- В `app/config.py` собраны все пути и параметры (TOP_K, CHUNK_MAX_CHARS, CHUNK_OVERLAP).

## Файлы

- [`pyproject.toml`](../../pyproject.toml)
- [`.gitignore`](../../.gitignore)
- [`app/config.py`](../../app/config.py)
- Папки: `app/`, `scripts/`, `data/raw/`, `data/processed/`, `data/index/`, `tests/`.

## Команда проверки

```bash
uv venv && uv sync
uv run python -c "import app.config"
```

## Результат

Зависимости устанавливаются без ошибок, импорт `app.config` работает.

Дальше: [iter_01_demo_data.md](iter_01_demo_data.md)
