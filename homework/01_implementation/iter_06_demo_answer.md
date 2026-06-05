# Iter 06: Demo Answer — отчёт

Ориентир: [app/prompts.py](../../app/prompts.py), [app/generator.py](../../app/generator.py), [scripts/check_generator.py](../../scripts/check_generator.py)

## Что сделано

- В `app/prompts.py` зафиксированы system-правила, `MIN_SCORE = 0.15`, тексты отказов.
- `app/generator.ask` собирает ответ из top-k (только чанки c `score >= MIN_SCORE`).
- Если релевантных нет — возвращается явный отказ `REFUSAL_NO_CONTEXT`.
- `scripts/check_generator.py` показывает positive/negative кейсы на корпусе рецептов.

## Файлы

- [`app/prompts.py`](../../app/prompts.py)
- [`app/generator.py`](../../app/generator.py)
- [`scripts/check_generator.py`](../../scripts/check_generator.py)

## Команда проверки

```bash
uv run python scripts/check_generator.py
```

## Результат

- «Как приготовить борщ» → ответ из рецепта борща + источники.
- «Тыквенный крем-суп со сливками» → ответ из рецепта тыквенного супа.
- «Рецепт шоколадного брауни» → ответ из рецепта брауни.
- «Как починить смеситель в ванной?» → REFUSAL_NO_CONTEXT, источники с score < 0.15.

Дальше: [iter_07_streamlit_ui.md](iter_07_streamlit_ui.md)
