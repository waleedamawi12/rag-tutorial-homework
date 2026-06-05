"""Streamlit UI: вопрос -> фрагменты -> ответ -> источники.

Доработки относительно образца (улучшения из IMPROVEMENTS.md):
- ползунок MIN_SCORE в sidebar (пользователь сам выбирает порог);
- подсветка совпавших слов запроса в найденных фрагментах;
- список demo-вопросов адаптирован под кулинарный корпус.
"""

import html
import re

import streamlit as st

from app.config import INDEX_CHUNKS_JSONL, MATRIX_NPZ, TOP_K, VECTORIZER_PKL
from app.generator import ask, highlight_matches
from app.prompts import MIN_SCORE as DEFAULT_MIN_SCORE
from app.retriever import Retriever

DEMO_QUESTIONS = [
    "Как приготовить борщ?",
    "Тыквенный крем-суп со сливками",
    "Рецепт шоколадного брауни",
    "Как починить смеситель в ванной?",
]


def index_exists() -> bool:
    return all(p.exists() for p in (VECTORIZER_PKL, MATRIX_NPZ, INDEX_CHUNKS_JSONL))


@st.cache_resource
def load_retriever() -> Retriever:
    return Retriever()


def render_chunk(i: int, src: dict, query: str, expanded: bool = True) -> None:
    # В заголовок выносим название блюда — сразу видно, что нашлось.
    label = f"[{i}] {src['name']}  ·  score={src['score']:.3f}  ·  doc_id={src['doc_id']}"
    with st.expander(label, expanded=expanded):
        # Подсветка совпавших слов запроса в тексте чанка.
        highlighted = highlight_matches(src["text"], query)
        st.markdown(highlighted, unsafe_allow_html=True)


def render_fragments(sources: list[dict], query: str, min_score: float) -> None:
    st.subheader("Найденные фрагменты (top-k)")
    if not sources:
        st.info("Фрагменты не найдены.")
        return
    # Если все совпадения нулевые — это негативный кейс, фрагменты только шумят.
    if all(s["score"] <= 0.0 for s in sources):
        st.info("Релевантных фрагментов нет (score = 0). Запрос вне области корпуса.")
        return
    for i, src in enumerate(sources, 1):
        render_chunk(i, src, query, expanded=src["score"] >= min_score)


def render_sources(sources: list[dict], query: str) -> None:
    st.subheader("Источники")
    if not sources:
        st.info("Источники отсутствуют.")
        return
    for i, src in enumerate(sources, 1):
        render_chunk(i, src, query, expanded=False)


def main() -> None:
    st.set_page_config(page_title="RAG Tutorial — Кулинария", layout="wide")
    st.title("RAG Tutorial — Кулинария")
    st.caption("Учебный RAG: TF-IDF + demo-ответ с источниками. Корпус: 1100 рецептов.")

    if not index_exists():
        st.error(
            "Индекс не собран. Сначала выполните:\n\n"
            "`uv run python scripts/build_index.py`"
        )
        st.stop()

    st.sidebar.header("Demo-вопросы")
    for q in DEMO_QUESTIONS:
        if st.sidebar.button(q, use_container_width=True):
            st.session_state["question"] = q

    st.sidebar.header("Настройки поиска")
    min_score = st.sidebar.slider(
        "MIN_SCORE (порог релевантности)",
        min_value=0.0,
        max_value=1.0,
        value=float(DEFAULT_MIN_SCORE),
        step=0.05,
        help="Чанки с score ниже порога считаются нерелевантными и не попадают в ответ.",
    )
    top_k = st.sidebar.slider("top-k", min_value=1, max_value=10, value=TOP_K)

    question = st.text_input("Ваш вопрос", key="question")

    if st.button("Спросить", type="primary"):
        if not question.strip():
            st.warning("Введите вопрос.")
            st.stop()

        with st.spinner("Поиск..."):
            result = ask(
                question.strip(),
                k=top_k,
                retriever=load_retriever(),
                min_score=min_score,
            )

        render_fragments(result["sources"], question, min_score)

        st.subheader("Ответ")
        st.text(result["answer"])

        render_sources(result["sources"], question)


if __name__ == "__main__":
    main()
