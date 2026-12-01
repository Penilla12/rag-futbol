"""Configuración: todo se lee de variables de entorno (archivo .env)."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _int(name, default):
    return int(os.getenv(name, str(default)))


def _float(name, default):
    return float(os.getenv(name, str(default)))


# --- Gemini ---
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
EMBED_MODEL = os.getenv("EMBED_MODEL", "gemini-embedding-001")
GEN_MODEL = os.getenv("GEN_MODEL", "gemini-2.5-flash")
EMBED_DIM = _int("EMBED_DIM", 768)

# --- Decisiones de diseño del RAG ---
CHUNK_SIZE = _int("CHUNK_SIZE", 1000)      # caracteres por fragmento
CHUNK_OVERLAP = _int("CHUNK_OVERLAP", 150)  # caracteres repetidos entre fragmentos vecinos
TOP_K = _int("TOP_K", 5)                    # fragmentos recuperados por pregunta

# --- Límites de la capa gratuita ---
EMBED_BATCH = _int("EMBED_BATCH", 20)             # fragmentos por llamada de embeddings
PAUSE_SECONDS = _float("PAUSE_SECONDS", 10)       # espera entre lotes
EVAL_PAUSE_SECONDS = _float("EVAL_PAUSE_SECONDS", 8)  # espera entre preguntas de la evaluación

# --- Archivos ---
DOCS_DIR = ROOT / os.getenv("DOCS_DIR", "docs")
EVAL_DIR = ROOT / "eval"
EXTRACT_MODE = os.getenv("EXTRACT_MODE", "plain")  # plain | layout (si el PDF sale desordenado)

# --- PostgreSQL ---
# Dentro de Docker el host es "db" (lo fija docker-compose.yml).
# Desde tu PC, el puerto publicado es 5433.
DB = {
    "host": os.getenv("POSTGRES_HOST", "localhost"),
    "port": _int("POSTGRES_PORT", 5433),
    "dbname": os.getenv("POSTGRES_DB", "rag"),
    "user": os.getenv("POSTGRES_USER", "rag"),
    "password": os.getenv("POSTGRES_PASSWORD", "rag"),
}

# Frase exacta que el modelo debe usar cuando el contexto no contiene la respuesta
NO_INFO_PHRASE = "No encuentro esa información en el documento"
