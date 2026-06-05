"""Проверка demo-ответа (итерация 6) на кулинарном корпусе."""

from app.generator import ask


def show(label: str, question: str) -> None:
    print(f"\n--- {label}: «{question}» ---")
    result = ask(question)
    answer = result["answer"]
    print(f"Ответ:\n{answer[:600]}{'...' if len(answer) > 600 else ''}\n")
    print(f"Источников: {len(result['sources'])}")
    for i, src in enumerate(result["sources"], 1):
        print(f"  [{i}] doc_id={src['doc_id']}, score={src['score']:.4f}, name={src['name'][:60]}")


if __name__ == "__main__":
    show("Positive 1 (борщ)", "Как приготовить борщ?")
    show("Positive 2 (тыквенный суп)", "Тыквенный крем-суп со сливками")
    show("Positive 3 (брауни)", "Рецепт шоколадного брауни")
    show("Negative", "Как починить смеситель в ванной?")
