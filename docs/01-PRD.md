# PRD — Sistema RAG: "Pregunta a tus documentos"

## 1. Problema
Las empresas tienen conocimiento atrapado en PDFs, contratos, manuales y wikis.
Buscar una respuesta concreta implica leer documentos completos. Los LLMs genéricos
no conocen esos documentos privados y alucinan cuando se les pregunta sobre ellos.

## 2. Solución
Una aplicación donde el usuario sube sus documentos y hace preguntas en lenguaje
natural. El sistema responde **solo con información de los documentos**, citando
la fuente exacta de cada afirmación.

## 3. Usuarios objetivo
- **Pyme/equipo interno**: consultar políticas, contratos, manuales de producto.
- **Profesional independiente**: abogados, contadores, consultores con documentación extensa.
- **Reclutador técnico (caso portfolio)**: evalúa criterio de ingeniería del autor.

## 4. Casos de uso principales
1. Indexar una carpeta de documentos (PDF/TXT/MD) en un clic.
2. Pregunta puntual con respuesta citada ("¿cuántos días de vacaciones acumulo?").
3. Conversación multi-turno que mantiene contexto.
4. Ver las fuentes exactas que sustentan cada respuesta (confianza/auditoría).

## 5. Alcance MVP (v0.1)
- Formatos: PDF, TXT, MD.
- Interfaz: CLI + web (Streamlit).
- Citas inline [n] con score de similitud.
- Memoria conversacional dentro de la sesión.

**Fuera de alcance v0.1**: autenticación, multi-tenant, OCR de escaneados,
re-ranking, evaluación automática (van en v0.2+, ver Plan de Implementación).

## 6. Métricas de éxito
- Respuesta correcta y citada en >85% de preguntas con respuesta presente en los docs.
- "No está en los documentos" cuando la respuesta no existe (0 alucinaciones toleradas).
- Indexación de 100 páginas en <2 minutos en CPU.

## 7. Riesgos
- Alucinación pese al prompt → mitigar con system prompt estricto + citas obligatorias.
- PDFs con mal layout → calidad de extracción limita todo el pipeline.
- Privacidad: los embeddings se calculan localmente; solo el contexto recuperado viaja a la API.

---
### 📚 Para estudiar (PRD)
- **Por qué RAG y no fine-tuning**: RAG actualiza conocimiento sin reentrenar, es auditable
  (citas) y más barato. Fine-tuning enseña *estilo/formato*, no hechos actualizables.
- **Alucinación**: el LLM genera texto plausible sin sustento. RAG la reduce porque
  restringe la generación a contexto recuperado ("grounding").
- Concepto clave: *separar conocimiento (vector DB) de razonamiento (LLM)*.
