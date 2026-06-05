# Vision — техническое видение проекта

> Идея продукта: [00_project_idea.md](00_project_idea.md)
> Данные: [DATA.md](DATA.md)

**Учебный кулинарный RAG** на собственном корпусе из 1100 русских рецептов:
локально, просто, с ответом и источниками.

---

## 1. Технологии

Минимальный стек — только то, без чего MVP не работает.

| Слой | Выбор | Комментарий |
|------|-------|-------------|
| Язык | **Python 3.10+** | — |
| Окружение | **uv** + `.venv` | venv через uv; локально, не коммитим |
| UI | **Streamlit** | один entry point, видны top-k, score, ответ, источники |
| Поиск | **TF-IDF + cosine similarity** (`scikit-learn`) | без torch и тяжёлых моделей; ищет по совпадению слов, не по «смыслу» |
| Индекс | **Локальные файлы** (`data/index/`) | `vectorizer.pkl` + `matrix.npz` + `chunks.jsonl` — без ChromaDB и без сервера |
| LLM | **Только demo-режим** | ответ собирается из найденных чанков по правилам system prompt; внешний API не используем |
| Данные | **Сгенерированный корпус кулинарных рецептов** (`data/raw/datasets.json`) | 1100 записей: категория × блюдо × вариация |
| Тесты | **pytest** | chunking, retrieval, demo-ответ, sources |
| Зависимости | **`pyproject.toml`** + uv | `uv sync`; без pip/poetry/conda |

### Данные (как устроено)

1. `scripts/prepare_datasets.py` детерминированно (seed=42) генерирует 1100
   уникальных рецептов из комбинаторики категорий, базовых блюд и вариаций.
2. Каждая запись имеет `id`, `name`, `text` (на русском): категория, ингредиенты,
   нумерованные шаги, совет по подаче.
3. `scripts/ingest.py` нормализует и пишет `data/processed/documents.jsonl`.
4. `app/chunker.py` режет на чанки (max 400 символов, overlap 50).
5. `scripts/build_index.py` фитит TF-IDF и сохраняет индекс.

### Ограничение TF-IDF (осознанно)

Поиск по ключевым словам: синонимы и сильные перефразировки могут пропускаться.
Для учебного MVP это приемлемо: pipeline тот же, что и с embeddings — только
шаг построения индекса отличается. Расширение до embeddings описано в
`homework/IMPROVEMENTS.md`.

### Не используем в MVP

ChromaDB, sentence-transformers, torch, LangChain / LlamaIndex, FastAPI, Docker,
reranking, hybrid search, OpenAI, Kaggle API, pandas для анализа CSV,
pip/poetry/conda (используем **uv**).

### Окружение (как запускать)

```bash
uv venv          # создать .venv
uv sync          # установить зависимости из pyproject.toml
```

---

## 2. Как строится индекс

```
data/raw/datasets.json
        │  prepare_datasets.py (опц.)
        ▼
ingest.py → data/processed/documents.jsonl
        │
        ▼
chunker.py → data/processed/chunks.jsonl
        │
        ▼
build_index.py → data/index/vectorizer.pkl + matrix.npz + chunks.jsonl
```

- Один скрипт `scripts/build_index.py` запускает всю цепочку end-to-end.
- TF-IDF фитится на текстах чанков (без стоп-слов — учим, что и зачем фильтровать, в IMPROVEMENTS).

## 3. Как работает поиск

1. Streamlit получает вопрос.
2. `app/retriever.Retriever.search(query, k=TOP_K)`:
   - векторизует запрос тем же `TfidfVectorizer`;
   - считает cosine similarity по всем чанкам;
   - возвращает top-k с полями `text`, `doc_id`, `name`, `score`.
3. `app/generator.ask`:
   - фильтрует hits с `score >= MIN_SCORE`;
   - собирает ответ из релевантных фрагментов;
   - либо явный отказ, если релевантных нет.

## 4. Граница ответа

- Каждый ответ содержит **источники**: `doc_id`, имя, фрагмент, score.
- Без релевантных фрагментов — **отказ** (`REFUSAL_NO_CONTEXT`).
- Никакой генерации «по памяти LLM» — этот шаг откладываем в улучшения.

## 5. Запуск

```bash
uv venv
uv sync
uv run python scripts/build_index.py
uv run streamlit run app/main.py
```

UI откроется на [http://localhost:8501](http://localhost:8501).
