from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from typing import List


def build_faiss_index(chunks: List[str], save_path: str = "faiss_index"):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.from_texts(chunks, embedding=embeddings)
    vector_store.save_local(save_path)

    return vector_store


def load_faiss_index(save_path: str = "faiss_index"):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return FAISS.load_local(
        save_path,
        embeddings,
        allow_dangerous_deserialization=True
    )
