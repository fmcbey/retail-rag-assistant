"""Retrieve relevant product documents from ChromaDB."""

from langchain_core.documents import Document
from langchain_chroma import Chroma

from src.config import settings
from src.embeddings import create_vector_store


def get_retriever(
    vector_store: Chroma | None = None,
    top_k: int | None = None,
    category_filter: str | None = None,
):
    if vector_store is None:
        vector_store = create_vector_store()

    search_kwargs = {"k": top_k or settings.top_k}
    if category_filter:
        search_kwargs["filter"] = {"category": category_filter}

    return vector_store.as_retriever(search_kwargs=search_kwargs)


def search(
    query: str,
    top_k: int | None = None,
    category_filter: str | None = None,
) -> list[Document]:
    retriever = get_retriever(top_k=top_k, category_filter=category_filter)
    return retriever.invoke(query)
