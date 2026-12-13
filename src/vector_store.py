import faiss
import numpy as np
from typing import List, Dict, Tuple


class FAISSVectorStore:
    def __init__(self, dimension: int):
        # Inner product on normalized vectors equals Cosine Similarity (-1 to 1)
        self.index = faiss.IndexFlatIP(dimension)
        self.documents: List[Dict] = []

    def add_documents(self, embeddings: np.ndarray, documents: List[Dict]):
        if len(embeddings) != len(documents):
            raise ValueError("Number of embeddings must match number of documents.")
        self.index.add(embeddings)
        self.documents.extend(documents)

    def search(self, query_embedding: np.ndarray, top_k: int = 3) -> List[Tuple[Dict, float]]:
        k = min(top_k, len(self.documents))
        if k == 0:
            return []

        scores, indices = self.index.search(query_embedding, k)
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx != -1:
                results.append((self.documents[idx], float(score)))
        return results