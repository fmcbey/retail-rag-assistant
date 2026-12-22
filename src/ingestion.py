"""Load product catalog and prepare documents for embedding."""

import json
from pathlib import Path

from langchain_core.documents import Document

from src.config import settings


def load_catalog(path: str | None = None) -> list[dict]:
    catalog_path = Path(path or settings.catalog_path)
    with open(catalog_path, encoding="utf-8") as f:
        return json.load(f)


def product_to_document(product: dict) -> Document:
    text_parts = [
        f"Product: {product['name']}",
        f"Category: {product['category']} > {product['subcategory']}",
        f"Color: {product['color']}",
        f"Fabric: {product['fabric']}",
        f"Price: ${product['price']}",
        f"Season: {product['season']}",
        f"Style: {', '.join(product['style_tags'])}",
        f"Sizes: {', '.join(product['sizes'])}",
        f"In Stock: {'Yes' if product['in_stock'] else 'No'}",
        f"Care: {product['care_instructions']}",
        f"Description: {product['description']}",
    ]
    return Document(
        page_content="\n".join(text_parts),
        metadata={
            "id": product["id"],
            "sku": product["sku"],
            "name": product["name"],
            "category": product["category"],
            "subcategory": product["subcategory"],
            "color": product["color"],
            "price": product["price"],
            "season": product["season"],
            "in_stock": product["in_stock"],
        },
    )


def load_documents(path: str | None = None) -> list[Document]:
    catalog = load_catalog(path)
    return [product_to_document(p) for p in catalog]
