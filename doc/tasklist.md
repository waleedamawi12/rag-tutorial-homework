# Tasklist — итерационный план разработки

Опирается на: @vision.md · @conventions.md · @00_project_idea.md · @workflow.md · @DATA.md

**Правило:** одна итерация = один проверяемый результат. Не переходить дальше,
пока текущий шаг не протестирован.

---

## Отчёт по прогрессу

| Итерация | Название | Статус | Проверка |
|:--------:|----------|:------:|----------|
| 0 | Каркас проекта | OK | `uv sync` без ошибок |
| 1 | Корпус рецептов | OK | JSON читается, 1100 рецептов |
| 2 | Ingestion | OK | `documents.jsonl` создан |
| 3 | Chunking | OK | `chunks.jsonl`, тест chunking |
| 4 | Индекс TF-IDF | OK | файлы в `data/index/` |
| 5 | Retrieval | OK | top-k + score в консоли |
| 6 | Demo-ответ | OK | ответ + источники без UI |
| 7 | Streamlit UI | OK | demo-вопросы + фильтр score + подсветка |
| 8 | Тесты и README | OK | `pytest` green, README воспроизводим |
| 9 | Документ о данных | OK | `doc/DATA.md` — источник, формат, что индексируется |
| 10 | Улучшение из IMPROVEMENTS | OK | в UI: фильтр по score + подсветка совпавших слов |

**Текущая итерация:** все выполнены
**Готовность MVP:** 11 / 11

---

## Итерация 0 — Каркас проекта

- pyproject.toml — зависимости: streamlit, scikit-learn, pytest
- .gitignore — `.venv/`, `data/index/`, `__pycache__/`
- Папки: `app/`, `scripts/`, `data/raw/`, `data/processed/`, `data/index/`, `tests/`
- `app/config.py` — пути, `TOP_K`, размер чанка

**Проверка:**

```bash
uv venv && uv sync
uv run python -c "import app.config"
```

---

## Итерация 1 — Корпус рецептов

- `scripts/prepare_datasets.py` — генерирует 1100 рецептов из комбинаторики
  категорий, базовых блюд и вариаций (seed=42 для повторяемости).
- `data/raw/datasets.json` — итоговый корпус с полями `id`, `name`, `text`.

**Проверка:**

```bash
uv run python scripts/prepare_datasets.py
uv run python -c "import json; d=json.load(open('data/raw/datasets.json')); print(len(d['datasets']))"
# 1100
```

---

## Итерация 2 — Ingestion

- `scripts/ingest.py` — JSON → `data/processed/documents.jsonl`.
- Очистка текста, метаданные (`doc_id`, `name`, `source_file`).

**Проверка:**

```bash
uv run python scripts/ingest.py
# Записано 1100 документов
```

---

## Итерация 3 — Chunking

- `app/chunker.py` — нарезка по абзацам, max 400 символов, overlap 50.
- Выход: `data/processed/chunks.jsonl`.

**Проверка:**

```bash
uv run pytest tests/test_chunking.py -v
```

---

## Итерация 4 — Индекс TF-IDF

- `scripts/build_index.py` — ingest + chunk + TF-IDF fit.
- Сохранение: `data/index/vectorizer.pkl`, `matrix.npz`, `chunks.jsonl`.

**Проверка:**

```bash
uv run python scripts/build_index.py
# → три файла в data/index/, размер матрицы напечатан
```

---

## Итерация 5 — Retrieval

- `app/retriever.py` — загрузка индекса, cosine top-k.
- Возврат: `text`, `doc_id`, `name`, `score`.

**Проверка:**

```bash
uv run python scripts/check_retrieval.py
```

---

## Итерация 6 — Demo-ответ

- `app/prompts.py` — system-правила (только по контексту, отказ без данных).
- `app/generator.py` — ответ из top-k + список источников.

**Проверка:**

```bash
uv run python scripts/check_generator.py
```

---

## Итерация 7 — Streamlit UI

- `app/main.py` — поле вопроса, top-k фрагменты, ответ, источники.
- Сообщение, если индекс не собран.
- Реализованное улучшение: ползунок `MIN_SCORE` и подсветка совпавших слов.

**Проверка:**

```bash
uv run streamlit run app/main.py
```

Demo-вопросы:

1. «Как приготовить борщ?» → рецепт борща
2. «Тыквенный крем-суп со сливками» → рецепт тыквенного супа
3. «Рецепт шоколадного брауни» → рецепт брауни
4. «Как починить смеситель в ванной?» → отказ (negative)

---

## Итерация 8 — Тесты и README

- `tests/test_chunking.py`, `tests/test_retrieval.py`, `tests/test_generator.py` — ≥5 тестов.
- Корневой `README.md` — uv, build_index, streamlit, demo-вопросы.

**Проверка:**

```bash
uv run pytest tests/ -v
```

---

## Итерация 9 — Документ о данных

- `doc/DATA.md` — источник, формат, что индексируем / не индексируем.
- Раздел «Назначение репозитория»: для кого, что демонстрирует, границы MVP.

**Проверка:**

```bash
uv run python -c "
from pathlib import Path
t = Path('doc/DATA.md').read_text(encoding='utf-8')
for s in ['## Источники данных', '## Назначение репозитория', '## Что индексируем']:
    assert s in t, f'нет раздела: {s}'
print('OK')
"
```

---

## Итерация 10 — Улучшение из IMPROVEMENTS

В UI реализованы 2 улучшения из списка:

- ползунок `MIN_SCORE` в sidebar — пользователь сам выбирает порог релевантности.
- подсветка совпавших слов запроса в найденных фрагментах.

В `homework/IMPROVEMENTS.md` дополнительно описаны 2 направления развития:
embeddings (sentence-transformers) и hybrid search (TF-IDF + embeddings).

---

## Критерий «MVP готов»

- Все итерации выполнены (см. таблицу прогресса).
- 3 demo-вопроса дают ответ с источником; 1 negative — отказ.
- Студент может пройти путь: `data/raw/` → index → Streamlit.
- `doc/DATA.md` описывает данные и назначение репозитория.
- `homework/` содержит планирование, итерации и заполненный SUBMISSION.md.
