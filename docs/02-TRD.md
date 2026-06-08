# TRD — Sistema RAG

## 1. Arquitectura

```
            INDEXACIÓN (offline)
docs/ ──> ingest ──> chunking ──> embeddings ──> ChromaDB
          (pypdf)    (párrafos     (MiniLM-L6,    (persistente,
                      + overlap)    local, CPU)    cosine)

            CONSULTA (online)
pregunta ──> embedding ──> búsqueda top-k ──> prompt con contexto ──> Claude ──> respuesta + citas
```

## 2. Decisiones técnicas y justificación

| Decisión | Elección | Alternativas | Por qué |
|---|---|---|---|
| Framework | Ninguno (API directa) | LangChain, LlamaIndex | Control total, sin magia, mejor para explicar en entrevista |
| Embeddings | all-MiniLM-L6-v2 (local) | OpenAI/Voyage API | Gratis, privado, suficiente para MVP; swap fácil vía config |
| Vector DB | ChromaDB | Pinecone, pgvector, FAISS | Persistente, cero infra, API simple. pgvector para producción |
| LLM | claude-sonnet-4-6 | GPT, Llama | Buena relación calidad/costo, ventana grande |
| Chunking | Por párrafos, ~800 chars, overlap 150 | Fijo, semántico, por tokens | Respeta unidades de significado; overlap evita cortar ideas |
| UI | Streamlit | Next.js, Gradio | MVP en horas, no días. Next.js si se vende a cliente |

## 3. Módulos

| Módulo | Responsabilidad |
|---|---|
| `config.py` | Settings desde env (12-factor app) |
| `ingest.py` | Archivos → texto plano (`Document`) |
| `chunking.py` | Texto → `Chunk[]` con id, fuente, índice |
| `embeddings.py` | Texto → vectores normalizados |
| `vectorstore.py` | Persistencia y búsqueda por similitud |
| `generator.py` | Prompt + contexto → respuesta citada |
| `pipeline.py` | Orquesta todo (fachada) |

## 4. Requisitos no funcionales
- Indexación 100 páginas < 2 min (CPU).
- Latencia de respuesta < 8 s (dominada por el LLM).
- Datos locales: solo top-k chunks viajan a la API.
- Configuración 100% por variables de entorno.

## 5. Manejo de errores
- Archivo no soportado → se ignora silenciosamente (log futuro).
- PDF sin texto extraíble → documento omitido.
- API caída → excepción propagada al UI con mensaje claro (v0.2: retry con backoff).

---
### 📚 Para estudiar (TRD)
- **Embedding**: vector denso (~384 dims aquí) que captura el *significado* del texto.
  Textos similares → vectores cercanos. Buscar = comparar distancias.
- **Similitud coseno**: ángulo entre vectores; con vectores normalizados equivale al
  producto punto. Score 1 = idénticos, 0 = sin relación.
- **HNSW**: índice de grafos que permite búsqueda aproximada en millones de vectores
  sin comparar contra todos (lo usa Chroma por dentro).
- **Trade-off chunk size**: chunks chicos = retrieval preciso pero sin contexto;
  grandes = más contexto pero ruido y menos precisión. 500-1000 chars es buen punto de partida.
