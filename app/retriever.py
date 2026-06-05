"""Retrieval: загрузка TF-IDF индекса и поиск top-k по cosine similarity.

Особенность homework-решения: дедупликация результатов по `doc_id` —
если несколько чанков относятся к одному документу, в выдачу попадает
только лучший. Это решает проблему top-k, забитой вариантами одного блюда.
"""

import pickle
from pathlib import Path

import scipy.sparse
from sklearn.metrics.pairwise import cosine_similarity

from app.chunker import load_documents
from app.config import (
    INDEX_CHUNKS_JSONL,
    MATRIX_NPZ,
    TOP_K,
    VECTORIZER_PKL,
)


class Retriever:
    def __init__(
        self,
        vectorizer_path: Path = VECTORIZER_PKL,
        matrix_path: Path = MATRIX_NPZ,
        chunks_path: Path = INDEX_CHUNKS_JSONL,
    ) -> None:
        self.vectorizer = self._load_vectorizer(vectorizer_path)
        self.matrix = self._load_matrix(matrix_path)
        self.chunks = load_documents(chunks_path)

        if self.matrix.shape[0] != len(self.chunks):
            raise ValueError("Число строк матрицы не совпадает с числом чанков")

    @staticmethod
    def _load_vectorizer(path: Path):
        if not path.exists():
            raise FileNotFoundError(
                f"Индекс не найден: {path}. Запустите: uv run python scripts/build_index.py"
            )
        with path.open("rb") as f:
            return pickle.load(f)

    @staticmethod
    def _load_matrix(path: Path) -> scipy.sparse.csr_matrix:
        if not path.exists():
            raise FileNotFoundError(
                f"Индекс не найден: {path}. Запустите: uv run python scripts/build_index.py"
            )
        return scipy.sparse.load_npz(path)

    def search(self, query: str, k: int = TOP_K, dedup_by_doc: bool = True) -> list[dict]:
        """Top-k результатов по cosine similarity.

        При `dedup_by_doc=True` (по умолчанию) на каждый `doc_id` берётся
        только лучший чанк — это убирает дубликаты в top-k.
        """
        if not query.strip():
            return []

        query_vec = self.vectorizer.transform([query.strip()])
        scores = cosine_similarity(query_vec, self.matrix).flatten()

        # Сортируем все чанки по убыванию score и идём по порядку, набирая top-k.
        sorted_indices = scores.argsort()[::-1]

        results: list[dict] = []
        seen_doc_ids: set = set()
        for idx in sorted_indices:
            chunk = self.chunks[idx]
            doc_id = chunk["doc_id"]
            if dedup_by_doc and doc_id in seen_doc_ids:
                continue
            seen_doc_ids.add(doc_id)
            results.append(
                {
                    "text": chunk["text"],
                    "doc_id": doc_id,
                    "name": chunk["name"],
                    "score": float(scores[idx]),
                }
            )
            if len(results) >= k:
                break
        return results
