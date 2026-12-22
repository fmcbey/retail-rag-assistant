"""FastAPI backend for Retail RAG Assistant."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.chain import build_chain, ask
from src.embeddings import create_vector_store

_chain = None
_retriever = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _chain, _retriever
    vector_store = create_vector_store()
    count = vector_store._collection.count()
    if count == 0:
        raise RuntimeError(
            "Vector store is empty. Run 'python -m src.embeddings' first to build the index."
        )
    _chain, _retriever = build_chain(vector_store)
    print(f"RAG chain ready — {count} products indexed")
    yield
    _chain = None
    _retriever = None


app = FastAPI(
    title="Retail RAG Assistant",
    description="RAG-powered product Q&A for fashion retail",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)


class Source(BaseModel):
    name: str
    sku: str
    category: str
    price: float


class QueryResponse(BaseModel):
    answer: str
    sources: list[Source]


@app.get("/health")
def health():
    return {"status": "ok", "products_indexed": _chain is not None}


@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    if _chain is None:
        raise HTTPException(status_code=503, detail="RAG chain not initialized")
    result = ask(request.question, chain=_chain, retriever=_retriever)
    return QueryResponse(**result)
