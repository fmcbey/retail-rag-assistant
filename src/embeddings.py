"""Embed product documents into ChromaDB."""

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

from src.config import settings
from src.ingestion import load_documents


def get_embedding_function() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(
        model=settings.embedding_model,
        openai_api_key=settings.openai_api_key,
    )


def create_vector_store(documents=None) -> Chroma:
    embeddings = get_embedding_function()
    if documents:
        return Chroma.from_documents(
            documents=documents,
            embedding=embeddings,
            persist_directory=settings.chroma_persist_dir,
            collection_name=settings.collection_name,
        )
    return Chroma(
        persist_directory=settings.chroma_persist_dir,
        embedding_function=embeddings,
        collection_name=settings.collection_name,
    )


def build_index():
    """Load catalog, embed, and persist to ChromaDB."""
    docs = load_documents()
    print(f"Loaded {len(docs)} documents")
    vector_store = create_vector_store(docs)
    print(f"Indexed {vector_store._collection.count()} documents to {settings.chroma_persist_dir}")
    return vector_store


if __name__ == "__main__":
    build_index()
