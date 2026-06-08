# Plan de Implementación — Sistema RAG

## v0.1 — MVP (esta entrega) ✅
- [x] Estructura de repo profesional (src/, tests/, docs/)
- [x] Ingesta PDF/TXT/MD
- [x] Chunking por párrafos con overlap + tests (6/6 ✅)
- [x] Embeddings locales (MiniLM) + ChromaDB persistente
- [x] Generación con Claude + citas [n] + memoria conversacional
- [x] CLI (`index`, `ask`, `chat`) + UI Streamlit
- [ ] **Tu tarea**: correr end-to-end con `docs_sample/` y tu API key

## v0.2 — Calidad de retrieval (semana 2)
- [ ] Query rewriting para chat multi-turno
- [ ] Streaming de respuestas en la UI
- [ ] Re-ranking del top-20 → top-5 (cross-encoder o LLM)
- [ ] Búsqueda híbrida: BM25 (keywords) + vectores
- [ ] Set de evaluación: 20 preguntas con respuesta esperada + script de scoring

## v0.3 — Producto (semana 3-4)
- [ ] API REST (FastAPI) separada del UI
- [ ] PostgreSQL + pgvector, multi-tenant
- [ ] OCR para PDFs escaneados (pytesseract)
- [ ] Deploy (Railway/Render) + demo pública para el CV

## Cómo correrlo

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                 # añade tu ANTHROPIC_API_KEY

python cli.py index ./docs_sample
python cli.py ask "¿Cuántos días de vacaciones acumula un empleado por mes?"
streamlit run app.py
```

## Plan de estudio paralelo (1 tema por sesión de trabajo)
1. Embeddings y similitud coseno → leer `embeddings.py` + jugar con 2-3 frases.
2. Chunking: cambiar `CHUNK_SIZE` (200 vs 2000) y comparar respuestas.
3. Prompt engineering: romper el system prompt de `generator.py` y ver cómo alucina.
4. Vector DBs: `count()`, `reset()`, mirar `.chroma/` por dentro.
5. Evaluación de RAG: precision/recall del retrieval; framework RAGAS.

---
### 📚 Para estudiar (Plan)
- **Evaluación antes que features**: sin un set de evaluación no puedes saber si
  re-ranking o híbrida mejoran algo. Es lo que diferencia un demo de un producto.
- **BM25 vs vectores**: keywords exactas (nombres, códigos) vs significado.
  Los sistemas serios combinan ambos.
