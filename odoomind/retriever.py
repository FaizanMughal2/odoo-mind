"""Cosine-similarity search over the pre-built index (plain NumPy, no vector DB)."""

from __future__ import annotations

import json
from dataclasses import dataclass

import numpy as np

from . import config, llm


@dataclass
class Hit:
    score: float
    chunk: dict  # id, title, section, source, module, text


class Retriever:
    def __init__(self, embeddings_file=config.EMBEDDINGS_FILE, chunks_file=config.CHUNKS_FILE):
        if not embeddings_file.exists() or not chunks_file.exists():
            raise FileNotFoundError("Index not found. Run: python scripts/build_index.py")
        self.matrix = np.load(embeddings_file).astype(np.float32)
        meta = json.loads(chunks_file.read_text(encoding="utf-8"))
        self.chunks: list[dict] = meta["chunks"]
        self.embedding_model = meta.get("embedding_model")
        if len(self.chunks) != self.matrix.shape[0]:
            raise ValueError("Index is inconsistent: chunk count and embedding count differ. Rebuild it.")
        if self.embedding_model and self.embedding_model != config.EMBEDDING_MODEL:
            raise ValueError(
                f"Index was built with {self.embedding_model} but config uses "
                f"{config.EMBEDDING_MODEL}. Rebuild the index."
            )
        self.modules = np.array([c["module"] for c in self.chunks])

    def search_vector(self, query_vec: np.ndarray, top_k: int = config.TOP_K,
                      module: str | None = None) -> list[Hit]:
        scores = self.matrix @ query_vec.astype(np.float32)  # rows are unit length -> cosine
        if module:
            scores = np.where(self.modules == module, scores, -np.inf)
        k = min(top_k, int(np.isfinite(scores).sum()))
        if k <= 0:
            return []
        top = np.argpartition(-scores, k - 1)[:k]
        top = top[np.argsort(-scores[top])]
        return [Hit(float(scores[i]), self.chunks[i]) for i in top]

    def search(self, query: str, top_k: int = config.TOP_K, module: str | None = None) -> list[Hit]:
        """Embed the query and return the top_k most similar chunks (optionally one module only)."""
        vec = llm.embed([query], kind="query")[0]
        return self.search_vector(vec, top_k, module)
