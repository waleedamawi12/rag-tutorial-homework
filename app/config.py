from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
DATA_INDEX = ROOT / "data" / "index"

RAW_DATASETS = DATA_RAW / "datasets.json"
DOCUMENTS_JSONL = DATA_PROCESSED / "documents.jsonl"
CHUNKS_JSONL = DATA_PROCESSED / "chunks.jsonl"

VECTORIZER_PKL = DATA_INDEX / "vectorizer.pkl"
MATRIX_NPZ = DATA_INDEX / "matrix.npz"
INDEX_CHUNKS_JSONL = DATA_INDEX / "chunks.jsonl"

# Параметры подобраны под кулинарный корпус: средний рецепт — 600–900 символов.
# При CHUNK_MAX_CHARS=1200 большинство рецептов помещается в один чанк целиком,
# поэтому в выдаче видны и ингредиенты, и шаги, а не их обрывки.
TOP_K = 3
CHUNK_MAX_CHARS = 1200
CHUNK_OVERLAP = 80
