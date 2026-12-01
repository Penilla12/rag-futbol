"""Acceso a PostgreSQL + pgvector. Todo el SQL del proyecto está en este archivo."""
import time

import psycopg
from pgvector.psycopg import register_vector
from psycopg.rows import dict_row

from . import config


def connect(retries=30):
    """Conecta (reintenta mientras el contenedor de la base arranca) y registra pgvector."""
    last = None
    for _ in range(retries):
        try:
            conn = psycopg.connect(**config.DB, autocommit=True)
            break
        except psycopg.OperationalError as e:
            last = e
            time.sleep(2)
    else:
        raise SystemExit(f"No pude conectar con PostgreSQL: {last}")
    conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
    register_vector(conn)
    conn.row_factory = dict_row  # filas como diccionarios (después de registrar pgvector)
    return conn


def ensure_schema(conn):
    conn.execute(
        f"""
        CREATE TABLE IF NOT EXISTS chunks (
            id         BIGSERIAL PRIMARY KEY,
            documento  TEXT NOT NULL,
            pagina     INT  NOT NULL,
            seccion    TEXT,
            chunk_idx  INT  NOT NULL,
            contenido  TEXT NOT NULL,
            embedding  vector({int(config.EMBED_DIM)}) NOT NULL,
            UNIQUE (documento, pagina, chunk_idx)
        )
        """
    )
    # Índice HNSW con distancia coseno (vector_cosine_ops <-> operador <=>)
    conn.execute(
        """
        CREATE INDEX IF NOT EXISTS chunks_embedding_hnsw
        ON chunks USING hnsw (embedding vector_cosine_ops)
        WITH (m = 16, ef_construction = 64)
        """
    )


def contar(conn):
    return conn.execute("SELECT count(*) AS n FROM chunks").fetchone()["n"]


def claves_existentes(conn, documento):
    rows = conn.execute(
        "SELECT pagina, chunk_idx FROM chunks WHERE documento = %s", (documento,)
    ).fetchall()
    return {(r["pagina"], r["chunk_idx"]) for r in rows}


def borrar_documento(conn, documento):
    conn.execute("DELETE FROM chunks WHERE documento = %s", (documento,))


def insertar(conn, pares):
    """pares = [(chunk, vector_numpy), ...]"""
    filas = [
        (c["documento"], c["pagina"], c["seccion"], c["chunk_idx"], c["contenido"], v)
        for c, v in pares
    ]
    with conn.cursor() as cur:
        cur.executemany(
            """
            INSERT INTO chunks (documento, pagina, seccion, chunk_idx, contenido, embedding)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (documento, pagina, chunk_idx) DO NOTHING
            """,
            filas,
        )


def buscar(conn, qvec, k):
    """Los k fragmentos más cercanos a la pregunta. `<=>` = distancia coseno (0 = idéntico)."""
    return conn.execute(
        """
        SELECT id, documento, pagina, seccion, contenido,
               embedding <=> %(q)s AS distancia
        FROM chunks
        ORDER BY embedding <=> %(q)s
        LIMIT %(k)s
        """,
        {"q": qvec, "k": k},
    ).fetchall()


def explicar(conn, qvec, k, forzar_indice=True):
    """Plan de ejecución de la búsqueda. Con tablas pequeñas Postgres prefiere recorrer todo
    (Seq Scan); `forzar_indice` lo desactiva para mostrar que el índice HNSW se usa."""
    lit = "[" + ",".join(f"{float(x):.6f}" for x in qvec) + "]"
    sql = f"EXPLAIN SELECT id FROM chunks ORDER BY embedding <=> '{lit}'::vector LIMIT {int(k)}"
    if forzar_indice:
        conn.execute("SET enable_seqscan = off")
    try:
        return [r["QUERY PLAN"] for r in conn.execute(sql).fetchall()]
    finally:
        if forzar_indice:
            conn.execute("RESET enable_seqscan")
