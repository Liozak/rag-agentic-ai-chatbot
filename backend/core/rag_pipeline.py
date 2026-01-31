from typing import Dict
from core.retriever import retrieve_context
from core.llm import generate_answer


SIMILARITY_THRESHOLD = 0.7


def rag_answer(question: str, k: int = 4) -> Dict:
    retrieved = retrieve_context(question, k=k)

    if not retrieved:
        return {
            "answer": "I cannot answer this based on the provided document.",
            "confidence": 0.0,
            "context": []
        }

    avg_score = sum(r["score"] for r in retrieved) / len(retrieved)

    if avg_score > SIMILARITY_THRESHOLD:
        return {
            "answer": "I cannot answer this based on the provided document.",
            "confidence": 0.0,
            "context": retrieved
        }

    context_text = "\n\n".join(r["content"] for r in retrieved)

    answer = generate_answer(context_text, question)

    confidence = max(0.0, 1.0 - avg_score)

    return {
        "answer": answer,
        "confidence": round(confidence, 2),
        "context": retrieved
    }
