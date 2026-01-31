from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from core.pdf_ingestion import load_pdf_text
from core.text_chunker import chunk_text
from core.retriever import retrieve_context
from core.rag_pipeline import rag_answer


app = FastAPI(title="rag_service")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/debug/pdf")
def debug_pdf():
    text = load_pdf_text("Ebook-Agentic-AI.pdf")
    return {"characters": len(text)}


@app.get("/debug/chunks")
def debug_chunks():
    text = load_pdf_text("Ebook-Agentic-AI.pdf")
    chunks = chunk_text(text)
    return {
        "num_chunks": len(chunks),
        "sample_chunk": chunks[0][:500]
    }


@app.get("/debug/retrieve")
def debug_retrieve(
    q: str = Query(..., description="Search query"),
    k: int = 4
):
    results = retrieve_context(q, k=k)
    return {
        "query": q,
        "results": results
    }

class AskRequest(BaseModel):
    query: str


@app.post("/ask")
def ask(req: AskRequest):
    retrieved = retrieve_context(req.query, k=4)

    answer = rag_answer(req.query)

    confidence = round(retrieved[0]["score"], 2) if retrieved else 0.0

    return {
        "answer": answer,
        "contexts": [r["text"] for r in retrieved],
        "confidence": confidence
    }


@app.get("/chat")
def chat(q: str):
    """
    Simple GET endpoint for quick manual testing.
    """
    return rag_answer(q)
