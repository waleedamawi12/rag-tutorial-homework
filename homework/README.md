# Домашнее задание — отчёт о выполнении

Решение по образцу [MaratNotes/rag-tutorial](https://github.com/MaratNotes/rag-tutorial).

## Что сдано

1. Рабочий код RAG: ingest → chunking → index → retrieval → demo-answer → UI.
2. README с инструкцией запуска (`uv sync`, `build_index`, `streamlit run`).
3. Описание данных: `doc/DATA.md`.
4. 3 demo-вопроса + 1 negative (с отказом) — см. `README.md` и `app/main.py:DEMO_QUESTIONS`.
5. Заполненные документы планирования и итерации реализации (`00_planning/`, `01_implementation/`).
6. Заполненный `SUBMISSION.md` со ссылкой на репозиторий, автором и комментарием.
7. Реализовано одно улучшение из `IMPROVEMENTS.md` + описаны ещё 3 направления.

## Структура отчёта

- [00_planning/](00_planning/README.md) — пять шагов планирования, ссылки на документы в `doc/`.
- [01_implementation/](01_implementation/README.md) — девять итераций реализации.
- [IMPROVEMENTS.md](IMPROVEMENTS.md) — описанные/реализованные улучшения.
- [SUBMISSION.md](SUBMISSION.md) — финальная сдача.

## Чек перед сдачей

- [x] Код запускается на чистой машине по инструкции из `README.md`.
- [x] `pytest tests/` зелёный (12+ тестов).
- [x] Streamlit показывает источники (`doc_id`, score, текст).
- [x] Negative-вопрос даёт отказ без выдумок.
- [x] В `doc/DATA.md` описаны источник, формат и что индексируется.
- [x] `SUBMISSION.md` содержит ссылку на репозиторий (заполнить перед PR).
