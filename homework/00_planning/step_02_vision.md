# Шаг 2: Vision — отчёт

Ориентир: [doc/vision.md](../../doc/vision.md)

## Что сделано

Зафиксирован стек, формат индекса, ограничения, способ запуска. Vision уточняет
@00_project_idea.md техническими деталями.

## Какие файлы

- Создан: [`doc/vision.md`](../../doc/vision.md)

## Заполненный чеклист

- [x] Технологии — Python 3.10+, uv, Streamlit, scikit-learn (TF-IDF), pytest.
- [x] Как строится индекс — ingest → chunks → TF-IDF (vectorizer.pkl + matrix.npz).
- [x] Как работает поиск — cosine similarity по TF-IDF, фильтр MIN_SCORE.
- [x] Что не используем в MVP — embeddings, vector DB, LLM, LangChain, pandas-анализ.
- [x] Как запускать — `uv venv && uv sync && uv run python scripts/build_index.py
      && uv run streamlit run app/main.py`.

## Проверка

```bash
test -f doc/vision.md && echo OK
grep -c "Технологии\|индекс\|поиск\|MVP\|запускать" doc/vision.md
```

## Результат

Понятная техническая рамка, по которой реализован весь pipeline.

Дальше: [step_03_conventions.md](step_03_conventions.md)
