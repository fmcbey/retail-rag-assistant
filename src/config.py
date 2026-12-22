from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    openai_api_key: str = ""
    chroma_persist_dir: str = "./chroma_db"
    embedding_model: str = "text-embedding-3-small"
    llm_model: str = "gpt-4o-mini"
    collection_name: str = "retail_products"
    top_k: int = 5
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    streamlit_port: int = 8501
    catalog_path: str = str(Path(__file__).parent.parent / "data" / "catalog" / "products.json")

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
