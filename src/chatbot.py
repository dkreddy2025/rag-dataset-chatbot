from typing import Dict
from src.data_loader import load_and_clean_dataset
from src.preprocessing import prepare_documents
from src.embeddings import EmbeddingGenerator
from src.vector_store import FAISSVectorStore
from src.retriever import Retriever
from src.llm import GroqLLMGenerator


class RAGChatbot:
    def __init__(
        self,
        dataset_path: str = "data/college_faq.csv",
        model_name: str = "openai/gpt-oss-120b",
        top_k: int = 3,
        similarity_threshold: float = 0.40,
    ):
        self.df = load_and_clean_dataset(dataset_path)
        self.documents = prepare_documents(self.df)

        self.embedder = EmbeddingGenerator()
        texts = [doc["text"] for doc in self.documents]
        embeddings = self.embedder.encode_texts(texts)

        self.vector_store = FAISSVectorStore(dimension=embeddings.shape[1])
        self.vector_store.add_documents(embeddings, self.documents)

        self.retriever = Retriever(
            embedding_generator=self.embedder,
            vector_store=self.vector_store,
            top_k=top_k,
            similarity_threshold=similarity_threshold,
        )
        self.llm = GroqLLMGenerator(model_name=model_name)

    def ask(self, query: str) -> Dict:
        retrieved_docs = self.retriever.retrieve(query)
        answer = self.llm.generate_answer(query, retrieved_docs)
        return {
            "question": query,
            "answer": answer,
            "sources": retrieved_docs,
        }