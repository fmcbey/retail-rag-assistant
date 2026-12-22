"""Tests for the ingestion pipeline."""

import json
from pathlib import Path

from src.ingestion import load_catalog, product_to_document, load_documents

CATALOG_PATH = str(Path(__file__).parent.parent / "data" / "catalog" / "products.json")


def test_load_catalog():
    catalog = load_catalog(CATALOG_PATH)
    assert isinstance(catalog, list)
    assert len(catalog) == 500


def test_load_catalog_fields():
    catalog = load_catalog(CATALOG_PATH)
    required_fields = {"id", "sku", "name", "category", "subcategory", "color",
                       "sizes", "price", "fabric", "care_instructions", "season",
                       "style_tags", "in_stock", "description"}
    for product in catalog[:10]:
        assert required_fields.issubset(product.keys())


def test_product_to_document():
    catalog = load_catalog(CATALOG_PATH)
    doc = product_to_document(catalog[0])
    assert "Product:" in doc.page_content
    assert "Category:" in doc.page_content
    assert doc.metadata["id"] == catalog[0]["id"]
    assert doc.metadata["sku"] == catalog[0]["sku"]


def test_load_documents():
    docs = load_documents(CATALOG_PATH)
    assert len(docs) == 500
    assert all(hasattr(d, "page_content") for d in docs)
    assert all(hasattr(d, "metadata") for d in docs)


def test_categories_distribution():
    catalog = load_catalog(CATALOG_PATH)
    categories = {p["category"] for p in catalog}
    expected = {"Outerwear", "Tops", "Bottoms", "Dresses", "Accessories"}
    assert categories == expected
