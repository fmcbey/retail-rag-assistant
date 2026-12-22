# Retail RAG Assistant

**RAG-powered product Q&A system for fashion retail catalogs using LangChain, ChromaDB, and OpenAI.**

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![LangChain](https://img.shields.io/badge/LangChain-0.3-green)
![ChromaDB](https://img.shields.io/badge/ChromaDB-0.5-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-teal?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-1.40-red?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Problem

Retail product catalogs contain hundreds of items with detailed attributes — fabric, care instructions, sizing, seasonal availability, and styling notes. Customers need natural language access to this information without browsing through pages of listings.

Traditional keyword search fails when customers ask questions like *"What jackets are good for winter travel?"* or *"Do you have any formal dresses under $150?"*

## Solution

A **Retrieval-Augmented Generation (RAG)** pipeline that:

1. **Ingests** a product catalog (500 synthetic fashion items) into structured documents
2. **Embeds** product information using OpenAI embeddings into ChromaDB vector store
3. **Retrieves** the most relevant products using semantic similarity search
4. **Generates** natural language answers grounded in actual product data

The system exposes both a **FastAPI** backend for programmatic access and a **Streamlit** chat interface for interactive use.

## Architecture

```
Product Catalog (JSON)
       │
       ▼
  Ingestion Layer ──── Document chunking + metadata extraction
       │
       ▼
  Embedding Layer ──── OpenAI text-embedding-3-small → ChromaDB
       │
       ▼
  Retrieval Layer ──── Similarity search + metadata filtering
       │
       ▼
  RAG Chain ────────── LangChain RetrievalQA + GPT-4o-mini
       │
       ├──► FastAPI (/query endpoint)
       │
       └──► Streamlit (chat interface)
```

## Quick Start

### Prerequisites

- Python 3.11+
- OpenAI API key

### Setup

```bash
# Clone the repository
git clone https://github.com/fmcbey/retail-rag-assistant.git
cd retail-rag-assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### Generate Catalog & Build Index

```bash
# Generate synthetic product catalog (500 items)
python scripts/generate_catalog.py

# Build vector store index
python -m src.embeddings
```

### Run

```bash
# Start FastAPI backend
uvicorn api.main:app --reload

# In a separate terminal, start Streamlit UI
streamlit run app/streamlit_app.py
```

- API: http://localhost:8000
- API docs: http://localhost:8000/docs
- Chat UI: http://localhost:8501

### Docker

```bash
# Build and run both services
docker-compose up --build

# Or run API only
docker-compose up api
```

## API Usage

```bash
# Health check
curl http://localhost:8000/health

# Ask a question
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What jackets are good for winter?"}'
```

**Response:**

```json
{
  "answer": "For winter, I'd recommend the Classic Black Coat ($199.99) made from wool...",
  "sources": [
    {
      "name": "Classic Black Coat",
      "sku": "OUT-0042",
      "category": "Outerwear",
      "price": 199.99
    }
  ]
}
```

## Example Questions

- "What jackets are warm enough for winter travel?"
- "Show me formal dresses under $150"
- "What cotton tops do you have in blue?"
- "Which accessories are one-size-fits-all?"
- "What's the care instruction for silk items?"

## Project Structure

```
retail-rag-assistant/
├── api/
│   └── main.py              # FastAPI backend
├── app/
│   └── streamlit_app.py      # Streamlit chat UI
├── src/
│   ├── config.py             # Settings & environment
│   ├── ingestion.py          # Catalog loading & document creation
│   ├── embeddings.py         # OpenAI embeddings → ChromaDB
│   ├── retriever.py          # Similarity search
│   └── chain.py              # LangChain RAG chain
├── scripts/
│   └── generate_catalog.py   # Synthetic data generator
├── data/catalog/
│   └── products.json         # Generated product catalog
├── tests/
│   ├── test_ingestion.py
│   └── test_chain.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| RAG Framework | LangChain | Orchestrate retrieval + generation |
| Vector Database | ChromaDB | Store and search embeddings |
| Embeddings | OpenAI text-embedding-3-small | Semantic similarity |
| LLM | GPT-4o-mini | Answer generation |
| Backend | FastAPI | REST API |
| Frontend | Streamlit | Chat interface |
| Containerization | Docker | Reproducible deployment |

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_ingestion.py -v
```

## License

MIT License — see [LICENSE](LICENSE) for details.
