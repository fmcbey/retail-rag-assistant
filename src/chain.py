"""RAG chain: combine retriever with LLM for product Q&A using LCEL."""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI

from src.config import settings
from src.embeddings import create_vector_store
from src.retriever import get_retriever

PROMPT_TEMPLATE = """You are a helpful retail product assistant for a fashion store.
Use the following product information to answer the customer's question.
If you don't know the answer based on the provided products, say so honestly.
Always mention specific product names, prices, and key details when relevant.

Product Information:
{context}

Customer Question: {question}

Answer:"""

PROMPT = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)


def get_llm() -> ChatOpenAI:
    return ChatOpenAI(
        model=settings.llm_model,
        openai_api_key=settings.openai_api_key,
        temperature=0.3,
    )


def format_docs(docs):
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


def build_chain(vector_store=None):
    if vector_store is None:
        vector_store = create_vector_store()
    retriever = get_retriever(vector_store=vector_store)
    llm = get_llm()

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | PROMPT
        | llm
        | StrOutputParser()
    )
    return chain, retriever


def ask(question: str, chain=None, retriever=None) -> dict:
    if chain is None:
        chain, retriever = build_chain()
    answer = chain.invoke(question)
    source_docs = retriever.invoke(question) if retriever else []
    sources = []
    for doc in source_docs:
        sources.append({
            "name": doc.metadata.get("name", ""),
            "sku": doc.metadata.get("sku", ""),
            "category": doc.metadata.get("category", ""),
            "price": doc.metadata.get("price", 0),
        })
    return {
        "answer": answer,
        "sources": sources,
    }
