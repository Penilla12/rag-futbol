"""El corazón del RAG: pregunta -> embedding -> búsqueda en pgvector -> prompt aumentado -> Gemini."""
from . import config, db, llm

SYSTEM = f"""Eres un asistente que responde preguntas sobre las Reglas de Juego del fútbol (IFAB).
Reglas estrictas:
1. Usa ÚNICAMENTE la información de los FRAGMENTOS que se te entregan. No uses conocimiento externo ni inventes.
2. Después de cada afirmación cita el fragmento del que sale, con su número entre corchetes: [1], [2]...
3. Si los fragmentos no contienen la respuesta, responde exactamente: "{config.NO_INFO_PHRASE}." y nada más.
4. Si los fragmentos solo contienen una parte de la respuesta, responde esa parte y di qué falta.
5. Responde en español, de forma breve y precisa."""


def build_prompt(pregunta, fragmentos):
    """Prompt aumentado: fragmentos numerados (con su origen) + la pregunta."""
    partes = []
    for i, f in enumerate(fragmentos, 1):
        seccion = f", sección: {f['seccion']}" if f["seccion"] else ""
        partes.append(f"[{i}] (documento: {f['documento']}, página {f['pagina']}{seccion})\n{f['contenido']}")
    contexto = "\n\n".join(partes)
    return f"FRAGMENTOS:\n{contexto}\n\nPREGUNTA: {pregunta}\n\nRESPUESTA:"


def responder(conn, pregunta, k=None):
    k = k or config.TOP_K
    qvec = llm.embed([pregunta], "RETRIEVAL_QUERY")[0]   # 1. pregunta -> vector
    fragmentos = db.buscar(conn, qvec, k)                # 2. vecinos más cercanos en pgvector
    prompt = build_prompt(pregunta, fragmentos)          # 3. prompt aumentado
    respuesta = llm.generate(prompt, SYSTEM)             # 4. generación con Gemini
    return {
        "pregunta": pregunta,
        "respuesta": respuesta,
        "fragmentos": fragmentos,
        "prompt": prompt,
        "qvec": qvec,
    }
