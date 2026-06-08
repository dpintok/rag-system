"""Streamlit UI: upload documents, index them, chat with citations.

Run with: streamlit run app.py
"""
import sys
import tempfile
from pathlib import Path

import streamlit as st

sys.path.insert(0, "src")

from rag.pipeline import RagPipeline  # noqa: E402

st.set_page_config(page_title="RAG - Document Q&A", page_icon="📄")
st.title("📄 Pregunta a tus documentos")


@st.cache_resource
def get_pipeline() -> RagPipeline:
    return RagPipeline()


pipeline = get_pipeline()

with st.sidebar:
    st.header("Indexar documentos")
    files = st.file_uploader(
        "Sube PDF, TXT o MD", type=["pdf", "txt", "md"], accept_multiple_files=True
    )
    if st.button("Indexar") and files:
        with tempfile.TemporaryDirectory() as tmp:
            for f in files:
                Path(tmp, f.name).write_bytes(f.getvalue())
            with st.spinner("Indexando..."):
                n = pipeline.index(tmp)
        st.success(f"{n} fragmentos indexados")
    st.caption(f"Fragmentos en la base: {pipeline.store.count()}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("Haz una pregunta sobre tus documentos"):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            history = st.session_state.messages[:-1]
            answer = pipeline.ask(question, history=history)
        st.markdown(answer.text)
        with st.expander("Fuentes"):
            for i, s in enumerate(answer.sources, 1):
                st.markdown(f"**[{i}] {s.source}** (score {s.score:.2f})")
                st.caption(s.text[:300] + "...")
    st.session_state.messages.append({"role": "assistant", "content": answer.text})
