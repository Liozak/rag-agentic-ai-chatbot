RAG-Based Agentic AI Chatbot

Overview

This project implements a Retrieval-Augmented Generation (RAG) chatbot that answers user queries strictly based on a provided knowledge base, namely the Agentic AI eBook (Ebook-Agentic-AI.pdf).

The system ingests the PDF, chunks the content, generates vector embeddings, retrieves the most relevant document sections for a query, and generates an answer grounded only in the retrieved context. The focus of this project is correctness, grounding, and clarity of the RAG pipeline rather than UI complexity.

No low-code or no-code AI platforms were used.

Objectives

Build a RAG-based chatbot in pure Python

Ensure responses are strictly grounded in the PDF

Implement document ingestion, chunking, embedding, and retrieval manually

Expose a simple API for querying the system

Return the final answer, retrieved context, and a confidence score

Architecture
High-level flow

PDF Ingestion
The Agentic AI eBook is loaded and converted into raw text.

Text Chunking
The text is split into overlapping chunks to preserve semantic meaning across boundaries.

Embedding Generation
Each chunk is converted into a vector embedding using a sentence-transformer model.

Vector Storage & Retrieval
Embeddings are stored in a vector index (FAISS).
For each query, the most semantically similar chunks are retrieved.

RAG Inference Pipeline
Retrieved chunks are passed as context to the language model, which generates an answer constrained to the provided information.

API Layer
A FastAPI backend exposes a /ask endpoint for interaction.

Tech Stack

Python 3

FastAPI – REST API

LangChain – document loading, embeddings, and retrieval utilities

FAISS – vector similarity search

Sentence Transformers – text embeddings

Vanilla HTML / CSS / JavaScript – lightweight demo UI

No AI coding platforms, low-code tools, or no-code tools were used.

Project Structure
rag_service/
│
├── backend/
│   ├── bootstrap.py          # FastAPI entry point
│   ├── requirements.txt
│   ├── Ebook-Agentic-AI.pdf
│   └── core/
│       ├── pdf_ingestion.py
│       ├── text_chunker.py
│       ├── retriever.py
│       └── rag_pipeline.py
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
└── README.md


Setup Instructions

1. Clone the repository
git clone <your-repo-url>
cd rag_service/backend

2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

3. Install dependencies
pip install -r requirements.txt

4. Run the backend
uvicorn bootstrap:app --reload


The API will be available at:

http://127.0.0.1:8000


Swagger UI:

http://127.0.0.1:8000/docs

API Usage
POST /ask

Request body:

{
  "query": "What is agentic AI?"
}


Response:

{
  "answer": "...",
  "contexts": ["...", "..."],
  "confidence": 0.81
}


answer → generated response grounded in the document

contexts → retrieved document chunks used for answering

confidence → similarity-based confidence score derived from retrieval

Sample Queries

What is agentic AI?

How does agentic AI differ from traditional generative AI?

What business benefits of agentic AI are discussed?

What risks or limitations are mentioned in the document?

How does agentic AI improve decision-making?

Is agentic AI production-ready according to the ebook?

Notes & Design Decisions

The system is designed to minimize hallucination by restricting generation to retrieved document context.

Retrieval similarity scores are used as a lightweight confidence signal.

A minimal frontend is included to demonstrate end-to-end inference without frontend framework overhead.

The project prioritizes clarity and correctness over advanced UI features.