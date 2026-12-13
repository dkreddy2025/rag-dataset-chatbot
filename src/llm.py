import os
from typing import List, Dict
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

FALLBACK_RESPONSE = (
    "I could not find this information in the provided dataset."
)


class GroqLLMGenerator:
    def __init__(self, model_name: str = "openai/gpt-oss-120b"):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found in environment variables."
            )
        self.client = Groq(api_key=api_key)
        self.model_name = model_name

    def generate_answer(self, query: str, retrieved_docs: List[Dict]) -> str:
        # Guardrail 1: Refuse immediately if no documents passed the
        # similarity threshold
        if not retrieved_docs:
            return FALLBACK_RESPONSE

        # Pass ONLY the retrieved dataset records as context
        context_blocks = [
            f"[Record {doc['doc_id'] + 1}]: {doc['text']}"
            for doc in retrieved_docs
        ]
        context_str = "\n".join(context_blocks)

        # Guardrail 2: Strict system prompt prohibiting outside knowledge
        
        system_prompt = (
            "Answer using only the retrieved context. "
            "If the context does not contain the answer, say: "
            f'"{FALLBACK_RESPONSE}" '
            "Do not invent facts. "
            "If the question is about a specific group (such as international "
            "students) that the context does not mention, treat the answer as "
            "not found."
        )

        user_prompt = f"Context:\n{context_str}\n\nQuestion: {query}\nAnswer:"

        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.0,
                max_tokens=1024,
                reasoning_effort="low",
            )
            content = response.choices[0].message.content
            return content.strip() if content else FALLBACK_RESPONSE
        except Exception as e:
            return f"Error communicating with LLM API: {str(e)}"