"""Consola de preguntas.

    python -m app.ask                      # modo interactivo
    python -m app.ask "¿Cuánto dura un partido?"
    python -m app.ask --prompt "..."       # además muestra el prompt completo enviado a Gemini

Comandos en modo interactivo:  :prompt (mostrar/ocultar prompt)  :explain (plan de pgvector)
                               :k 3 (cambiar nº de fragmentos)  :q (salir)
"""
import argparse

from . import config, db, rag


def mostrar(res, ver_prompt):
    print("\n=== RESPUESTA ===")
    print(res["respuesta"])
    print("\n=== FRAGMENTOS RECUPERADOS (distancia coseno: menor = más parecido) ===")
    for i, f in enumerate(res["fragmentos"], 1):
        print(f"[{i}] distancia {f['distancia']:.3f} | pág. {f['pagina']} | {f['seccion'] or '-'}")
        txt = f["contenido"].replace("\n", " ")
        print("    " + txt[:350] + ("…" if len(txt) > 350 else ""))
    if ver_prompt:
        print("\n=== PROMPT ENVIADO A GEMINI ===")
        print(rag.SYSTEM + "\n\n" + res["prompt"])


def main():
    ap = argparse.ArgumentParser(description="Preguntas sobre las Reglas de Juego (RAG)")
    ap.add_argument("pregunta", nargs="*")
    ap.add_argument("--prompt", action="store_true", help="muestra el prompt completo")
    ap.add_argument("-k", type=int, default=config.TOP_K, help="fragmentos a recuperar")
    args = ap.parse_args()

    conn = db.connect()
    db.ensure_schema(conn)
    if db.contar(conn) == 0:
        raise SystemExit("La base está vacía. Primero ejecuta: python -m app.ingest")

    ver_prompt, k, ultima = args.prompt, args.k, None
    if args.pregunta:
        mostrar(rag.responder(conn, " ".join(args.pregunta), k), ver_prompt)
        return

    print(f"RAG de las Reglas de Juego | {db.contar(conn)} fragmentos | k={k} | modelo {config.GEN_MODEL}")
    print("Escribe tu pregunta (:q para salir, :prompt, :explain, :k N)")
    while True:
        try:
            q = input("\nPregunta> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not q:
            continue
        if q in (":q", "salir"):
            break
        if q == ":prompt":
            ver_prompt = not ver_prompt
            print(f"Mostrar prompt: {'sí' if ver_prompt else 'no'}")
            continue
        if q.startswith(":k"):
            try:
                k = int(q.split()[1])
                print(f"k = {k}")
            except (IndexError, ValueError):
                print("Uso: :k 3")
            continue
        if q == ":explain":
            if ultima is None:
                print("Haz primero una pregunta.")
            else:
                print("\n".join(db.explicar(conn, ultima["qvec"], k)))
            continue
        try:
            ultima = rag.responder(conn, q, k)
            mostrar(ultima, ver_prompt)
        except Exception as e:  # p. ej. cuota agotada: no cerramos la consola
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
