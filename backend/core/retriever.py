from typing import List, Dict
from core.embedding_store import load_faiss_index


def retrieve_context(
    query: str,
    k: int = 4
) -> List[Dict]:
    """
    Retrieve top-k relevant chunks for a given query.
    """
    vector_store = load_faiss_index()

    docs_with_scores = vector_store.similarity_search_with_score(
        query,
        k=k
    )

    results = []
    for doc, score in docs_with_scores:
        results.append({
            "content": doc.page_content,
            "score": float(score)
        })

    return results
