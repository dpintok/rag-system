# 📄 RAG System — Ask Your Private Documents

Question-answering over private documents (PDF, TXT, MD) with **source citations**.
Built with the Anthropic API directly — no LangChain — to keep every step explicit
and auditable.

## Features
- Index a folder of PDFs/TXT/MD in one command
- Answers grounded ONLY in your documents, with inline citations `[n]`
- Multi-turn chat with conversation memory
- Local embeddings (free, private) + persistent ChromaDB
- CLI and Streamlit web UI

## Architecture

```
docs → ingest → chunking → local embeddings → ChromaDB
question → embed → top-k search → Claude + context → cited answer
```

## Quickstart

```bash
pip install -r requirements.txt
cp .env.example .env          # add your ANTHROPIC_API_KEY

python cli.py index ./docs_sample
python cli.py ask "How many vacation days per month?"
streamlit run app.py          # web UI
```

## Tests

```bash
pytest tests/ -q
```

## Project docs
Full documentation in [`docs/`](docs/): PRD, TRD, UI/UX design, app flows,
backend schema and implementation roadmap.

## Stack
Python · Anthropic API (Claude) · ChromaDB · sentence-transformers · Streamlit
