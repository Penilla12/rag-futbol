"""Chunking: parte el texto de cada página en fragmentos de ~CHUNK_SIZE caracteres con solapamiento.

Se corta SIEMPRE en límites de oración (nunca a mitad de frase), y el solapamiento se
construye repitiendo las últimas oraciones del fragmento anterior.
"""
import re

SENT_SPLIT = re.compile(r"(?<=[.!?;:])\s+(?=[A-ZÁÉÍÓÚÑ0-9¿¡•(\"“])")
MIN_CHUNK = 40  # fragmentos más cortos que esto son ruido (títulos sueltos, restos)


def _pieces(text, size):
    """Oraciones; una oración más larga que `size` se parte en palabras."""
    out = []
    for s in (s.strip() for s in SENT_SPLIT.split(text)):
        while len(s) > size:
            cut = s.rfind(" ", 0, size)
            if cut <= 0:
                cut = size
            out.append(s[:cut])
            s = s[cut:].lstrip()
        if s:
            out.append(s)
    return out


def split_text(text, size, overlap):
    pieces = _pieces(text, size)
    chunks, cur, cur_len = [], [], 0
    for p in pieces:
        if cur and cur_len + len(p) + 1 > size:
            chunks.append(" ".join(cur))
            # solapamiento: conserva las últimas oraciones que quepan en `overlap`
            keep, kl = [], 0
            for q in reversed(cur):
                if kl + len(q) + 1 > overlap:
                    break
                keep.insert(0, q)
                kl += len(q) + 1
            while keep and kl + len(p) + 1 > size:  # que el nuevo fragmento no se pase de size
                kl -= len(keep.pop(0)) + 1
            cur, cur_len = keep, kl
        cur.append(p)
        cur_len += len(p) + 1
    if cur:
        chunks.append(" ".join(cur))
    return [c for c in chunks if len(c) >= MIN_CHUNK]


def make_chunks(pages, documento, size, overlap):
    chunks = []
    for p in pages:
        for idx, contenido in enumerate(split_text(p["texto"], size, overlap)):
            chunks.append(
                {
                    "documento": documento,
                    "pagina": p["pagina"],
                    "seccion": p["seccion"],
                    "chunk_idx": idx,
                    "contenido": contenido,
                }
            )
    return chunks
