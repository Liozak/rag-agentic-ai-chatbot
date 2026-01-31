import os


def generate_answer(context: str, question: str) -> str:
    """
    LLM wrapper.

    If GEMINI_API_KEY is configured and a model is available,
    this can be extended to call Gemini/OpenAI/etc.

    Fallback behavior (used by default):
    - Returns the most relevant grounded context.
    """

    if not context.strip():
        return "I cannot answer this based on the provided document."

    return (
        "Based on the provided document, here is the most relevant information:\n\n"
        + context[:1500]
    )
