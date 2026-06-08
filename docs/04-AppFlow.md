# AppFlow — Sistema RAG

## Flujo 1: Indexación

```
Usuario sube archivos
   │
   ▼
¿Extensión soportada (.pdf/.txt/.md)? ──no──> ignorar archivo
   │ sí
   ▼
Extraer texto (pypdf / lectura directa)
   │
   ▼
¿Texto no vacío? ──no──> omitir documento
   │ sí
   ▼
Dividir en chunks (~800 chars, overlap 150)
   │
   ▼
Calcular embeddings (lote, local)
   │
   ▼
Upsert en ChromaDB (id = fuente::índice)   ← idempotente: re-indexar no duplica
   │
   ▼
Mostrar "N fragmentos indexados"
```

## Flujo 2: Pregunta con cita

```
Usuario escribe pregunta
   │
   ▼
Embedding de la pregunta (mismo modelo que los docs ¡siempre!)
   │
   ▼
Búsqueda top-5 por similitud coseno en ChromaDB
   │
   ▼
Construir prompt:
   system  = reglas (solo contexto, citar [n], admitir ignorancia)
   user    = excerpts numerados + pregunta
   history = turnos previos (memoria conversacional)
   │
   ▼
Claude genera respuesta
   │
   ▼
UI: respuesta + expander con fuentes y scores
```

## Flujo 3: Conversación multi-turno
Cada turno repite el Flujo 2 pero el retrieval usa **solo la pregunta nueva**,
y el historial completo va en `messages`. Limitación conocida: una repregunta
como "¿y eso aplica a contratistas?" recupera mal porque le falta contexto.
Solución v0.2: *query rewriting* (el LLM reescribe la pregunta con el contexto
del historial antes del retrieval).

---
### 📚 Para estudiar (AppFlow)
- **Idempotencia**: `upsert` con ids deterministas permite re-indexar sin duplicar.
- **Query rewriting / condensación**: técnica estándar para RAG conversacional.
- **Por qué el mismo modelo de embeddings**: vectores de modelos distintos viven en
  espacios distintos; compararlos no tiene sentido geométrico.
