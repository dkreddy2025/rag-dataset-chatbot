from typing import List, Dict
from src.embeddings import EmbeddingGenerator
from src.vector_store import FAISSVectorStore


class Retriever:
    def __init__(
        self,
        embedding_generator: EmbeddingGenerator,
        vector_store: FAISSVectorStore,
        top_k: int = 3,
        similarity_threshold: float = 0.40,
    ):
        self.embedding_generator = embedding_generator
        self.vector_store = vector_store
        self.top_k = top_k
        self.similarity_threshold = similarity_threshold

    def retrieve(self, query: str) -> List[Dict]:
        query_embedding = self.embedding_generator.encode_query(query)
        raw_results = self.vector_store.search(query_embedding, top_k=self.top_k)

        relevant_docs = []
        for doc, score in raw_results:
            if score >= self.similarity_threshold:
                relevant_docs.append({
                    "doc_id": doc["doc_id"],
                    "text": doc["text"],
                    "metadata": doc["metadata"],
                    "score": round(score, 4),
                })
        return relevant_docs