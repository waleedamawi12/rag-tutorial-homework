"""Тесты нарезки текста на чанки."""

from app.chunker import chunk_document, chunk_text, run
from app.config import CHUNK_MAX_CHARS, CHUNK_OVERLAP, CHUNKS_JSONL


def test_chunk_text_respects_max_size():
    text = "Абзац один.\n\n" + "слово " * 200
    chunks = chunk_text(text, max_chars=400, overlap=50)
    assert chunks
    assert all(len(c) <= 400 for c in chunks)


def test_chunk_text_splits_by_paragraphs():
    text = "Первый абзац про безработицу.\n\nВторой абзац про инфляцию."
    chunks = chunk_text(text, max_chars=400, overlap=50)
    assert len(chunks) == 1
    assert "безработицу" in chunks[0]
    assert "инфляцию" in chunks[0]


def test_chunk_text_overlap_preserves_word_boundary():
    """Overlap не должен резать слова посередине (новое требование)."""
    para1 = "первый " * 60
    para2 = "второй " * 60
    text = f"{para1.strip()}\n\n{para2.strip()}"
    chunks = chunk_text(text, max_chars=400, overlap=50)
    assert len(chunks) >= 2
    # Начало второго чанка либо пустое (если overlap не дал целого слова),
    # либо начинается с целого слова — не с обрывка.
    head = chunks[1][:20]
    assert "первы" not in head or head.startswith("первый"), (
        f"overlap начинается с обрывка слова: {head!r}"
    )


def test_chunk_document_has_doc_id():
    doc = {
        "doc_id": "42",
        "name": "Тестовый датасет",
        "text": "Описание переменных: год, инфляция, ВВП.",
    }
    chunks = chunk_document(doc)
    assert len(chunks) == 1
    assert chunks[0]["doc_id"] == "42"
    assert chunks[0]["chunk_id"] == "42_0"
    assert chunks[0]["name"] == "Тестовый датасет"


def test_run_creates_chunks_jsonl(tmp_path):
    docs = tmp_path / "documents.jsonl"
    docs.write_text(
        '{"doc_id": "0", "name": "A", "text": "Короткий текст."}\n',
        encoding="utf-8",
    )
    out = tmp_path / "chunks.jsonl"
    count = run(input_path=docs, output_path=out)
    assert count == 1
    assert out.exists()
    line = out.read_text(encoding="utf-8").strip()
    assert '"doc_id": "0"' in line
