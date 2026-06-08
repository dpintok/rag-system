# Diseño UI/UX — Sistema RAG

## 1. Principios
1. **Confianza primero**: cada respuesta muestra sus fuentes. El usuario puede auditar.
2. **Cero fricción**: subir docs y preguntar, nada más. Sin configuración visible.
3. **Honestidad**: si la respuesta no está en los docs, se dice explícitamente.

## 2. Layout (Streamlit MVP)

```
┌─────────────┬──────────────────────────────────┐
│  SIDEBAR    │  📄 Pregunta a tus documentos     │
│             │                                  │
│ Indexar     │  [historial de chat]             │
│ [uploader]  │   Usuario: ¿cuántos días...?     │
│ [Indexar]   │   Bot: Acumulas 1,5 días [1]...  │
│             │     ▸ Fuentes (expandible)       │
│ Fragmentos  │                                  │
│ en base: 42 │  [input: haz una pregunta...]    │
└─────────────┴──────────────────────────────────┘
```

## 3. Estados clave
- **Vacío**: sin docs indexados → guiar al sidebar ("Sube tus documentos para empezar").
- **Indexando**: spinner + conteo final ("42 fragmentos indexados").
- **Pensando**: spinner en el chat (gestiona la espera de ~5s del LLM).
- **Respuesta**: texto con citas [n] + expander "Fuentes" con score y extracto.
- **Sin respuesta**: mensaje claro de que la info no está en los documentos.

## 4. Decisiones UX
- Fuentes colapsadas por defecto: no ensucian la lectura, pero están a un clic.
- Score visible (0-1): transparencia sobre la confianza del retrieval.
- Chat (no formulario): el caso real es iterativo, con repreguntas.

---
### 📚 Para estudiar (UI/UX)
- **UX de sistemas probabilísticos**: a diferencia del software clásico, el LLM puede
  fallar; el diseño debe comunicar incertidumbre (scores, fuentes, disclaimers).
- **Latencia percibida**: streaming de tokens (v0.2) hace que 5s se sientan como 1s.
- Patrón "citations-first" usado por Perplexity/Notion AI: la cita es la feature.
