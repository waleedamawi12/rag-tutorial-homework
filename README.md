# RAG Tutorial — Кулинарный корпус (homework solution)

Учебный RAG на 1100 русскоязычных кулинарных рецептах: TF-IDF + demo-ответ с источниками.
Pipeline: данные → чанки → индекс → поиск → ответ.

**Документы разработки:** [doc/00_project_idea.md](doc/00_project_idea.md) · [doc/vision.md](doc/vision.md) · [doc/conventions.md](doc/conventions.md) · [doc/tasklist.md](doc/tasklist.md) · [doc/workflow.md](doc/workflow.md) · [doc/DATA.md](doc/DATA.md)

**Домашнее задание:** [homework/README.md](homework/README.md) · [homework/IMPROVEMENTS.md](homework/IMPROVEMENTS.md) · [homework/SUBMISSION.md](homework/SUBMISSION.md)

## Что это

Решение домашнего задания по проекту [`MaratNotes/rag-tutorial`](https://github.com/MaratNotes/rag-tutorial). Pipeline тот же, что в образце, но:

- собственный кулинарный корпус из **1100 рецептов** (сгенерирован детерминированно в `scripts/prepare_datasets.py`, seed=42);
- в UI добавлены **2 улучшения** из `homework/IMPROVEMENTS.md`: ползунок `MIN_SCORE` и подсветка совпавших слов;
- расширены тесты (`tests/test_generator.py` — собственный набор).

## Требования

- Python 3.10+
- [uv](https://docs.astral.sh/uv/)

## Быстрый старт

```bash
# 1. Окружение
uv venv
uv sync

# 2. (опц.) перегенерировать корпус из шаблонов
uv run python scripts/prepare_datasets.py

# 3. Сборка индекса (ingest + chunk + TF-IDF)
uv run python scripts/build_index.py

# 4. Запуск UI
uv run streamlit run app/main.py
```

Откройте: http://localhost:8501

## Demo-вопросы

В sidebar приложения или в поле ввода:

| Вопрос | Ожидание |
|--------|----------|
| Как приготовить борщ? | рецепт борща, score > 0.3 |
| Тыквенный крем-суп со сливками | рецепт тыквенного супа, score > 0.3 |
| Рецепт шоколадного брауни | брауни (шоколадный/классический), score > 0.3 |
| Как починить смеситель в ванной? | отказ — таких записей в корпусе нет |

Другие рабочие запросы: `плов баранина`, `тирамису маскарпоне`, `хачапури с сыром`, `глинтвейн со специями`.

## Проверка из консоли

```bash
uv run pytest tests/ -v
uv run python scripts/check_retrieval.py
uv run python scripts/check_generator.py
```

## Структура проекта

```
homework_solution/
├── app/
│   ├── config.py       # пути, top_k, размер чанка
│   ├── chunker.py      # нарезка текста
│   ├── retriever.py    # TF-IDF + cosine top-k
│   ├── generator.py    # demo-ответ + highlight_matches
│   ├── prompts.py      # правила и отказы
│   └── main.py         # Streamlit UI (+ слайдер MIN_SCORE, подсветка)
├── scripts/
│   ├── prepare_datasets.py   # генератор корпуса 1100 рецептов
│   ├── ingest.py
│   ├── build_index.py
│   ├── check_retrieval.py
│   └── check_generator.py
├── data/
│   ├── raw/datasets.json
│   ├── processed/      # documents.jsonl, chunks.jsonl (генерируются)
│   └── index/          # vectorizer.pkl, matrix.npz (генерируются)
├── tests/
│   ├── test_chunking.py
│   ├── test_retrieval.py
│   └── test_generator.py   # собственный набор тестов (MIN_SCORE, подсветка)
├── doc/                # планирование (idea, vision, conventions, tasklist, workflow, DATA)
└── homework/           # отчёт по дз
```

## Пересборка индекса

После изменения `data/raw/datasets.json`:

```bash
uv run python scripts/build_index.py
```

## Реализованные улучшения

Описаны в [homework/IMPROVEMENTS.md](homework/IMPROVEMENTS.md). В коде:

1. Ползунок `MIN_SCORE` в sidebar — пользователь сам выбирает порог релевантности (`app/main.py`).
2. Подсветка совпавших слов запроса в найденных фрагментах (`app/generator.highlight_matches`).

## Ограничения MVP

- Поиск по словам (TF-IDF), не по смыслу — синонимы могут не находиться.
- Demo-режим: ответ из найденных чанков, без внешней LLM.
- Корпус сгенерирован программно, поэтому формулировки шагов однотипны.

## Автор

Решение домашнего задания: Амави Валид  (waleed.amawi.12@gmail.com)
