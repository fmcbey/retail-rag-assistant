"""Tests for the RAG chain (unit tests that don't call OpenAI)."""

from unittest.mock import MagicMock, patch

from langchain_core.documents import Document

from src.chain import PROMPT_TEMPLATE, ask


def test_prompt_template_has_variables():
    assert "{context}" in PROMPT_TEMPLATE
    assert "{question}" in PROMPT_TEMPLATE


def test_ask_returns_expected_structure():
    mock_chain = MagicMock()
    mock_chain.invoke.return_value = "Here are some jackets for winter."

    mock_retriever = MagicMock()
    mock_retriever.invoke.return_value = [
        Document(
            page_content="Product: Classic Black Coat",
            metadata={
                "name": "Classic Black Coat",
                "sku": "OUT-0001",
                "category": "Outerwear",
                "price": 199.99,
            },
        ),
    ]

    result = ask("What jackets are good for winter?", chain=mock_chain, retriever=mock_retriever)
    assert "answer" in result
    assert "sources" in result
    assert len(result["sources"]) == 1
    assert result["sources"][0]["name"] == "Classic Black Coat"
    assert result["sources"][0]["price"] == 199.99


def test_ask_empty_sources():
    mock_chain = MagicMock()
    mock_chain.invoke.return_value = "I don't have information about that."

    mock_retriever = MagicMock()
    mock_retriever.invoke.return_value = []

    result = ask("Do you sell electronics?", chain=mock_chain, retriever=mock_retriever)
    assert result["answer"] == "I don't have information about that."
    assert result["sources"] == []
