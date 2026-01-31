from core.pdf_ingestion import load_pdf_text
from core.text_chunker import chunk_text
from core.embedding_store import build_faiss_index


def main():
    print("Loading PDF...")
    text = load_pdf_text("Ebook-Agentic-AI.pdf")

    print("Chunking text...")
    chunks = chunk_text(text)
    print(f"Total chunks: {len(chunks)}")

    print("Building FAISS index...")
    build_faiss_index(chunks)

    print("FAISS index built and saved successfully.")


if __name__ == "__main__":
    main()
