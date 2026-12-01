"""Llamadas a la API de Gemini: embeddings y generación, con reintentos para la capa gratuita."""
import time

import numpy as np
from google import genai
from google.genai import errors, types

from . import config

_client = None


def client():
    global _client
    if _client is None:
        if not config.GEMINI_API_KEY or config.GEMINI_API_KEY.startswith("pon_aqui"):
            raise SystemExit("Falta GEMINI_API_KEY: ponla en el archivo .env")
        _client = genai.Client(api_key=config.GEMINI_API_KEY)
    return _client


def _con_reintentos(fn, intentos=6):
    """La capa gratuita responde 429 cuando se pasa del límite. Reintentamos con espera creciente."""
    espera = 10
    for n in range(1, intentos + 1):
        try:
            return fn()
        except errors.APIError as e:
            if e.code not in (429, 500, 503) or n == intentos:
                raise
            print(f"  [API {e.code}] reintento {n}/{intentos - 1} en {espera}s")
            time.sleep(espera)
            espera = min(espera * 2, 60)


def _es_v2():
    return config.EMBED_MODEL.startswith("gemini-embedding-2")


def embed(textos, task_type):
    """Vectores normalizados (norma 1). task_type: RETRIEVAL_DOCUMENT | RETRIEVAL_QUERY."""
    if _es_v2():  # gemini-embedding-2 no usa task_type: se indica con un prefijo en el texto
        pref = "task: search result | query: " if task_type == "RETRIEVAL_QUERY" else "title: none | text: "
        textos = [pref + t for t in textos]
        cfg = types.EmbedContentConfig(output_dimensionality=config.EMBED_DIM)
    else:
        cfg = types.EmbedContentConfig(task_type=task_type, output_dimensionality=config.EMBED_DIM)

    def llamar():
        r = client().models.embed_content(model=config.EMBED_MODEL, contents=textos, config=cfg)
        return [np.array(e.values, dtype=np.float32) for e in r.embeddings]

    vecs = _con_reintentos(llamar)
    # Con dimensiones reducidas (768 < 3072) el modelo no entrega vectores normalizados.
    return [v / np.linalg.norm(v) for v in vecs]


def generate(prompt, system):
    def llamar():
        r = client().models.generate_content(
            model=config.GEN_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(system_instruction=system, temperature=0.0),
        )
        return r.text

    return (_con_reintentos(llamar) or "(el modelo no devolvió texto)").strip()
