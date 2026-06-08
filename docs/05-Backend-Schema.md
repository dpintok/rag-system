# Esquema del Backend — Sistema RAG

## 1. Modelo de datos (en código)

```
Document            Chunk                    SearchResult
─────────           ─────────                ─────────
source: str    ──>  chunk_id: str (src::i)   chunk_id: str
text: str           source: str              source: str
                    text: str                text: str
                    index: int               score: float (0-1)

Answer
─────────
text: str
sources: SearchResult[]
```

## 2. Almacenamiento (ChromaDB, colección `documents`)

| Campo | Tipo | Contenido |
|---|---|---|
| id | str | `"manual.pdf::3"` — fuente + índice de chunk |
| embedding | float[384] | vector MiniLM normalizado |
| document | str | texto del chunk |
| metadata.source | str | ruta relativa del archivo |
| metadata.index | int | posición del chunk en el documento |

Índice: HNSW con espacio `cosine`. Persistencia en disco (`.chroma/`).

## 3. Evolución a producción (v1.0)

```sql
-- Con PostgreSQL + pgvector, multi-tenant:
CREATE TABLE documents (
  id          uuid PRIMARY KEY,
  tenant_id   uuid NOT NULL,
  source      text NOT NULL,
  created_at  timestamptz DEFAULT now()
);

CREATE TABLE chunks (
  id          uuid PRIMARY KEY,
  document_id uuid REFERENCES documents(id) ON DELETE CASCADE,
  content     text NOT NULL,
  embedding   vector(384),
  chunk_index int NOT NULL
);

CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops);
```

## 4. Contratos internos (si se expone como API REST)

```
POST /index        body: files[]            → { chunks_indexed: int }
POST /ask          body: { question, session_id } → { answer, sources[] }
GET  /collections/stats                     → { count: int }
```

---
### 📚 Para estudiar (Backend)
- **pgvector**: extensión de Postgres para vectores; permite joins entre datos
  relacionales y búsqueda semántica en una sola query. El paso natural a producción.
- **Multi-tenancy**: aislar datos por cliente (tenant_id + filtros en cada query).
- **Por qué metadata importa**: filtrar por fuente/fecha ANTES de la búsqueda
  vectorial mejora precisión y seguridad ("retrieval filtrado").
