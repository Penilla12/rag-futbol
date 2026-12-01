"""Evaluación: corre eval/preguntas.json y escribe eval/resultados.md y eval/resultados.json.

    python -m app.evaluate

Revisión automática (aproximada, hay que confirmarla leyendo la respuesta):
  - preguntas con respuesta: ¿los fragmentos recuperados contienen las palabras clave?
    (recuperación) y ¿la respuesta las menciona? (respuesta)
  - preguntas sin respuesta: ¿el modelo dijo que no encuentra la información?
"""
import json
import time
import unicodedata

from . import config, db, rag


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")


def contiene(texto, grupos):
    """Cada grupo es una lista de alternativas; basta una por grupo (así sirve en español o inglés)."""
    t = norm(texto)
    return all(any(norm(alt) in t for alt in grupo) for grupo in grupos)


def evaluar(conn, p):
    try:
        res = rag.responder(conn, p["pregunta"])
    except Exception as e:
        return {**p, "error": str(e), "respuesta": "", "fragmentos": []}
    ctx = " ".join(f["contenido"] for f in res["fragmentos"])
    abstuvo = norm(config.NO_INFO_PHRASE) in norm(res["respuesta"])
    r = {
        **p,
        "respuesta": res["respuesta"],
        "fragmentos": [
            {"pagina": f["pagina"], "seccion": f["seccion"], "distancia": round(float(f["distancia"]), 3),
             "contenido": f["contenido"]}
            for f in res["fragmentos"]
        ],
        "se_abstuvo": abstuvo,
    }
    if p["tipo"] != "sin_respuesta":
        r["recuperacion_ok"] = contiene(ctx, p["palabras_clave"])
        r["respuesta_ok"] = (not abstuvo) and contiene(res["respuesta"], p["palabras_clave"])
    return r


def marca(v):
    return "—" if v is None else ("sí" if v else "NO")


def escribir_md(resultados, ruta):
    con = [r for r in resultados if r["tipo"] != "sin_respuesta" and "error" not in r]
    sin = [r for r in resultados if r["tipo"] == "sin_respuesta" and "error" not in r]
    L = ["# Resultados de la evaluación", ""]
    L.append(f"Modelo: `{config.GEN_MODEL}` | embeddings: `{config.EMBED_MODEL}` ({config.EMBED_DIM} dim) | "
             f"k={config.TOP_K} | chunk={config.CHUNK_SIZE}/{config.CHUNK_OVERLAP}")
    L.append("")
    L.append(f"- Preguntas con respuesta en el documento: {len(con)}. "
             f"Recuperación automática OK: {sum(1 for r in con if r['recuperacion_ok'])}/{len(con)}. "
             f"Respuesta automática OK: {sum(1 for r in con if r['respuesta_ok'])}/{len(con)}.")
    L.append(f"- Preguntas sin respuesta en el documento: {len(sin)}. "
             f"El modelo se abstuvo correctamente: {sum(1 for r in sin if r['se_abstuvo'])}/{len(sin)}.")
    L.append("- La revisión automática solo busca palabras clave: confirmen cada caso leyendo la respuesta.")
    L += ["", "| # | Tipo | Pregunta | Recuperación | Respuesta | Se abstuvo | Mejor distancia |",
          "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(resultados, 1):
        mejor = f"{r['fragmentos'][0]['distancia']:.3f}" if r["fragmentos"] else "—"
        if "error" in r:
            L.append(f"| {i} | {r['tipo']} | {r['pregunta']} | ERROR | | | |")
            continue
        L.append(f"| {i} | {r['tipo']} | {r['pregunta']} | {marca(r.get('recuperacion_ok'))} | "
                 f"{marca(r.get('respuesta_ok'))} | {marca(r['se_abstuvo'] if r['tipo'] == 'sin_respuesta' else None)} | {mejor} |")
    L.append("")
    for i, r in enumerate(resultados, 1):
        L += [f"## {i}. {r['pregunta']}", "", f"Tipo: {r['tipo']}", ""]
        if r.get("esperado"):
            L += [f"Esperado (verificar contra el PDF): {r['esperado']}", ""]
        if "error" in r:
            L += [f"ERROR: {r['error']}", ""]
            continue
        L += ["Respuesta del sistema:", "", r["respuesta"], "", "Fragmentos recuperados:", ""]
        for j, f in enumerate(r["fragmentos"], 1):
            txt = f["contenido"].replace("\n", " ")
            L.append(f"{j}. pág. {f['pagina']} | {f['seccion'] or '-'} | distancia {f['distancia']} — {txt[:250]}…")
        L += ["", "Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? "
                  "¿por qué falló o acertó?", ""]
    ruta.write_text("\n".join(L), encoding="utf-8")


def main():
    preguntas = json.loads((config.EVAL_DIR / "preguntas.json").read_text(encoding="utf-8"))
    conn = db.connect()
    db.ensure_schema(conn)
    if db.contar(conn) == 0:
        raise SystemExit("La base está vacía. Primero ejecuta: python -m app.ingest")
    resultados = []
    for i, p in enumerate(preguntas, 1):
        print(f"[{i}/{len(preguntas)}] {p['pregunta']}")
        resultados.append(evaluar(conn, p))
        if i < len(preguntas):
            time.sleep(config.EVAL_PAUSE_SECONDS)  # límite de peticiones por minuto de la capa gratuita
    (config.EVAL_DIR / "resultados.json").write_text(
        json.dumps(resultados, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    escribir_md(resultados, config.EVAL_DIR / "resultados.md")
    print("Listo: eval/resultados.md y eval/resultados.json")


if __name__ == "__main__":
    main()
