# Submission

## Ссылка на репозиторий с заданием

- Repo URL: `<вставьте сюда ссылку на ваш Git-репозиторий после создания PR>`

## Автор

- ФИО / ник: waleed (waleed.amawi.12@gmail.com)

## Комментарий

**Что реализовано**

Полный pipeline RAG из образца `MaratNotes/rag-tutorial`:

- собственный корпус из **1100 русскоязычных кулинарных рецептов** (`scripts/prepare_datasets.py`, seed=42);
- ingest → chunking (max 400 символов, overlap 50) → TF-IDF индекс → cosine top-k retrieval;
- demo-ответ с источниками (`doc_id`, score, фрагмент), явный отказ при отсутствии контекста;
- Streamlit-UI с поиском, слайдером порога и подсветкой совпавших слов;
- набор demo-вопросов: 3 positive + 1 negative (см. `README.md`).

**Какие данные использованы**

Сгенерированный программно корпус из 6 категорий блюд (Супы, Салаты, Основные блюда, Десерты, Выпечка, Напитки) × базовые блюда × 10–13 вариаций × 20 региональных адаптаций. Источник данных — `scripts/prepare_datasets.py`, описание формата — `doc/DATA.md`. На каждом запуске с тем же seed получается одинаковый корпус.

**Что улучшено**

Из `homework/IMPROVEMENTS.md` реализовано направление **#3** — фильтр `MIN_SCORE` в UI и подсветка совпавших слов запроса. Описаны ещё три направления (embeddings, hybrid search, подключение LLM) с указанием файлов и критериев проверки.

**Тесты**

- `tests/test_chunking.py` — 5 тестов нарезки.
- `tests/test_retrieval.py` — 6 тестов retrieval/generator (из образца).
- `tests/test_generator.py` — **7 собственных тестов**: пустой запрос, отказ, positive case, фильтр по `min_score`, подсветка, экранирование HTML, состав ответа.

Все запускаются командой:

```bash
uv run pytest tests/ -v
```

**Структура сдачи**

В папке `homework_solution/` лежит полное решение со всеми планировочными
документами (`doc/*`), реализацией (`app/*`, `scripts/*`), тестами (`tests/*`)
и отчётом по дз (`homework/00_planning`, `homework/01_implementation`,
`homework/IMPROVEMENTS.md`, этот файл).
