"""Streamlit chat UI for Retail RAG Assistant."""

import streamlit as st
import httpx

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Retail RAG Assistant",
    page_icon="🛍️",
    layout="centered",
)

st.title("Retail RAG Assistant")
st.caption("Ask questions about our fashion product catalog — powered by RAG")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources"):
                for s in msg["sources"]:
                    st.markdown(f"- **{s['name']}** ({s['sku']}) — ${s['price']:.2f} [{s['category']}]")

if prompt := st.chat_input("Ask about our products..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching products..."):
            try:
                response = httpx.post(
                    f"{API_URL}/query",
                    json={"question": prompt},
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                answer = data["answer"]
                sources = data["sources"]
            except httpx.ConnectError:
                answer = "Cannot connect to the API server. Make sure it's running on port 8000."
                sources = []
            except Exception as e:
                answer = f"Error: {e}"
                sources = []

        st.markdown(answer)
        if sources:
            with st.expander("Sources"):
                for s in sources:
                    st.markdown(f"- **{s['name']}** ({s['sku']}) — ${s['price']:.2f} [{s['category']}]")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources,
    })
