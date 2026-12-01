# RAG sobre las Reglas de Juego del fútbol (IFAB)

Sistema RAG sencillo que responde preguntas en lenguaje natural sobre las **Reglas de Juego del IFAB** y cita los fragmentos (documento, página y sección) de donde saca la respuesta. Si el documento no contiene la respuesta, lo dice en vez de inventar.

Stack: PostgreSQL + **pgvector** (Docker) · Python (`psycopg`, `pypdf`, `google-genai`, sin LangChain) · API gratuita de **Gemini** (embeddings + generación).

## Requisitos

- Docker y Docker Compose
- Una API key gratuita de Gemini: <https://aistudio.google.com/apikey>
- El PDF de las Reglas de Juego dentro de `docs/` (ver `docs/LEEME.txt`)

## Puesta en marcha (un solo comando)

```bash
cp .env.example .env          # y pega tu GEMINI_API_KEY dentro de .env
docker compose up -d --build  # levanta PostgreSQL+pgvector y la app; la app ingiere el PDF de docs/
docker compose logs -f app    # (opcional) ver el progreso de la ingesta
```

La ingesta tarda unos minutos porque respeta los límites de la capa gratuita. Si se corta, volver a ejecutarla **continúa donde quedó**.

## Uso

```bash
# Consola interactiva (comandos: :prompt  :explain  :k 3  :q)
docker compose exec app python -m app.ask

# Una sola pregunta, mostrando también el prompt completo enviado a Gemini
docker compose exec app python -m app.ask --prompt "¿A qué distancia deben estar los rivales en un tiro libre?"

# Evaluación (10 preguntas) -> escribe eval/resultados.md y eval/resultados.json
docker compose exec app python -m app.evaluate

# Ver cómo se lee y se trocea el PDF sin gastar API ni base de datos
docker compose exec app python -m app.ingest --dry-run

# Repetir la ingesta desde cero
docker compose exec app python -m app.ingest --reset
```

Inspeccionar la base desde tu PC: `psql -h localhost -p 5433 -U rag rag` (clave `rag`).
Ejemplo: `SELECT pagina, seccion, left(contenido, 80) FROM chunks LIMIT 5;`

## Cómo funciona

```
PDF ──> limpieza ──> fragmentos ──> embeddings (Gemini) ──> PostgreSQL + pgvector
                                                                  │
pregunta ──> embedding ──> búsqueda por distancia coseno (top-k) ─┘
                                   │
                    prompt = reglas + fragmentos numerados + pregunta ──> Gemini ──> respuesta con citas [1] [2]
```

| Archivo | Qué hace |
|---|---|
| `app/pdf_text.py` | Lee el PDF, quita encabezados/pies y números de página, une palabras partidas, detecta la sección de cada página |
| `app/chunking.py` | Parte el texto en fragmentos con solapamiento, cortando en límites de oración |
| `app/llm.py` | Llamadas a Gemini (embeddings y generación) con reintentos ante 429/500/503 |
| `app/db.py` | **Todo el SQL**: tabla, índice HNSW, inserción, búsqueda por similitud, `EXPLAIN` |
| `app/rag.py` | Prompt aumentado y flujo pregunta → respuesta |
| `app/ingest.py`, `app/ask.py`, `app/evaluate.py` | Comandos: ingesta, consola de preguntas, evaluación |
| `eval/preguntas.json` | Conjunto de evaluación: 4 directas, 3 que combinan fragmentos, 3 sin respuesta en el documento |

## Decisiones de diseño

**Tamaño del fragmento: 1000 caracteres (~250 tokens), solapamiento de 150 (15 %).** Las reglas son párrafos cortos con condiciones y cifras ("a 9,15 m", "45 minutos"). Un fragmento mayor mezcla temas y su vector se vuelve "borroso"; uno menor separa una regla de sus excepciones. El solapamiento evita que una condición quede cortada entre dos fragmentos. Se corta siempre en límites de oración. Los valores se pueden cambiar en `.env` y comparar con la evaluación.

**Embeddings: `gemini-embedding-001` con 768 dimensiones.** El modelo entrega 3072 por defecto y admite reducirlas; 768 ocupa 4 veces menos espacio con muy poca pérdida de calidad. Como los vectores reducidos no vienen normalizados, los normalizamos nosotros. Se usan los tipos de tarea `RETRIEVAL_DOCUMENT` (fragmentos) y `RETRIEVAL_QUERY` (preguntas). A cada fragmento se le antepone el nombre de su sección antes de calcular el vector (en la base se guarda el texto sin ese título). Si `gemini-embedding-001` se retira, `EMBED_MODEL=gemini-embedding-2` también está soportado.

**Métrica: distancia coseno (`<=>`).** Compara la dirección de los vectores y no su longitud, que es lo que importa para medir parecido de significado, y es la medida con que se suelen comparar estos embeddings. Con vectores normalizados, coseno, producto interno y L2 dan el mismo orden; elegimos coseno por ser la más fácil de explicar (distancia 0 = idéntico).

**Índice: HNSW (`vector_cosine_ops`, m=16, ef_construction=64).** Frente a IVFFlat, HNSW no necesita "entrenarse" con datos (IVFFlat calcula sus clústeres al crearse, así que hay que crearlo con la tabla ya llena) y suele dar mejor equilibrio velocidad/recall. Frente a la búsqueda exacta, es aproximado. Con ~1000 fragmentos la búsqueda exacta también sería instantánea y con recall del 100 %: usamos HNSW porque es la técnica que escala y para poder explicarla; con tablas tan pequeñas el planificador de Postgres puede preferir recorrer todo (`:explain` fuerza el uso del índice para mostrarlo). La clase de operador del índice (`vector_cosine_ops`) debe coincidir con el operador de la consulta (`<=>`), si no, el índice no se usa.

**Recuperación: top-5.** Suficiente para preguntas que combinan 2-3 fragmentos sin llenar el prompt de ruido.

**Prompt.** Instrucciones del sistema (usar solo los fragmentos, citar con `[n]`, responder exactamente "No encuentro esa información en el documento." si falta) + fragmentos numerados con documento, página y sección + pregunta. Temperatura 0 para respuestas estables.

**Límites de la capa gratuita.** Embeddings por lotes de 20 con pausa de 10 s entre lotes; reintentos con espera creciente (10 s → 60 s) ante 429/500/503; la ingesta es reanudable (no repite fragmentos ya guardados); la evaluación deja 8 s entre preguntas. Los límites exactos de cada modelo se ven en <https://aistudio.google.com/rate-limit>.

## Privacidad

La API key va en `.env` (excluido de git). Según los términos de Gemini API que consultamos (versión de septiembre-octubre de 2025), en el uso gratuito Google puede usar el contenido enviado para mejorar sus productos; por eso **solo se usan documentos públicos** (las Reglas de Juego del IFAB). Conviene confirmar la versión vigente en <https://ai.google.dev/terms>.

## Limitaciones conocidas

- La "página" es la posición en el PDF (página 1 = primera hoja), no el número impreso.
- Las tablas y las ilustraciones del PDF no se leen bien como texto.
- Si la respuesta depende de varias reglas lejanas, top-5 puede no traer todas.
- La revisión automática de `app.evaluate` busca palabras clave: hay que confirmar cada respuesta leyéndola.
