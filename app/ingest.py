"""Ingesta: PDF -> texto limpio -> fragmentos -> embeddings (Gemini) -> PostgreSQL.

Uso (dentro del contenedor):
    python -m app.ingest --dry-run   # solo lee y trocea el PDF (no usa API ni base de datos)
    python -m app.ingest             # ingiere; si ya hay fragmentos, continúa donde se quedó
    python -m app.ingest --reset     # borra el documento de la base y lo ingiere de nuevo
"""
import argparse
import time
from pathlib import Path

from . import chunking, config, db, llm, pdf_text


def encontrar_pdf(arg):
    if arg:
        return Path(arg)
    pdfs = sorted(config.DOCS_DIR.glob("*.pdf"))
    if not pdfs:
        raise SystemExit(
            f"No hay ningún PDF en {config.DOCS_DIR}/. Descarga las Reglas de Juego del IFAB "
            "y guárdalas ahí (ver docs/LEEME.txt)."
        )
    if len(pdfs) > 1:
        print(f"Hay {len(pdfs)} PDFs en docs/; uso el primero: {pdfs[0].name}")
    return pdfs[0]


def texto_para_embedding(c):
    """Se antepone la sección al texto para dar contexto al vector (en la base se guarda sin ella)."""
    return f"{c['seccion']}\n{c['contenido']}" if c["seccion"] else c["contenido"]


def resumen(pages, chunks):
    vacias = [p["pagina"] for p in pages if len(p["texto"]) < 100]
    largos = [len(c["contenido"]) for c in chunks]
    print(f"Páginas: {len(pages)} | páginas casi vacías: {len(vacias)} {vacias[:15]}")
    if not chunks:
        raise SystemExit("No salió ningún fragmento: ¿el PDF es un escaneo sin texto?")
    print(
        f"Fragmentos: {len(chunks)} | largo (caracteres): mín {min(largos)}, "
        f"promedio {sum(largos) // len(largos)}, máx {max(largos)} "
        f"| CHUNK_SIZE={config.CHUNK_SIZE}, CHUNK_OVERLAP={config.CHUNK_OVERLAP}"
    )
    secciones = []
    for p in pages:
        if p["seccion"] and p["seccion"] not in secciones:
            secciones.append(p["seccion"])
    print(f"Secciones detectadas ({len(secciones)}): {secciones[:25]}")


def muestra(chunks):
    for c in (chunks[0], chunks[len(chunks) // 2], chunks[-1]):
        print(f"\n--- pág. {c['pagina']} | sección: {c['seccion']} | {len(c['contenido'])} caracteres ---")
        print(c["contenido"][:500])


def main():
    ap = argparse.ArgumentParser(description="Ingesta del PDF en PostgreSQL + pgvector")
    ap.add_argument("pdf", nargs="?", help="ruta del PDF (por defecto, el primero de docs/)")
    ap.add_argument("--reset", action="store_true", help="borra el documento y lo ingiere de cero")
    ap.add_argument("--dry-run", action="store_true", help="solo lee y trocea; no usa API ni base")
    args = ap.parse_args()

    pdf = encontrar_pdf(args.pdf)
    print(f"Leyendo {pdf.name} ...")
    pages = pdf_text.load_pages(pdf)
    chunks = chunking.make_chunks(pages, pdf.name, config.CHUNK_SIZE, config.CHUNK_OVERLAP)
    resumen(pages, chunks)

    if args.dry_run:
        muestra(chunks)
        return

    conn = db.connect()
    db.ensure_schema(conn)
    if args.reset:
        db.borrar_documento(conn, pdf.name)
        print("Documento borrado de la base.")

    hechas = db.claves_existentes(conn, pdf.name)
    pendientes = [c for c in chunks if (c["pagina"], c["chunk_idx"]) not in hechas]
    if not pendientes:
        print(f"Ya está ingerido ({len(hechas)} fragmentos). Usa --reset para repetirlo.")
        return
    if hechas:
        print(f"Continúo: ya había {len(hechas)} fragmentos, faltan {len(pendientes)}.")

    total_lotes = -(-len(pendientes) // config.EMBED_BATCH)
    t0 = time.time()
    for n, i in enumerate(range(0, len(pendientes), config.EMBED_BATCH), start=1):
        lote = pendientes[i : i + config.EMBED_BATCH]
        vecs = llm.embed([texto_para_embedding(c) for c in lote], "RETRIEVAL_DOCUMENT")
        db.insertar(conn, list(zip(lote, vecs)))
        print(f"  lote {n}/{total_lotes} | guardados {i + len(lote)}/{len(pendientes)} | {time.time() - t0:.0f}s")
        if n < total_lotes:
            time.sleep(config.PAUSE_SECONDS)  # respeta el límite de tokens por minuto
    print(f"Listo: {db.contar(conn)} fragmentos en la base.")


if __name__ == "__main__":
    main()
