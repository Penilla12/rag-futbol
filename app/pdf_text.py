"""Lectura del PDF, limpieza del texto y detección de la sección (regla) de cada página."""
import re
from collections import Counter

from pypdf import PdfReader

from . import config

# Encabezado corrido de las páginas del IFAB: "Reglas de Juego 2026/27 | 11 El fuera de juego"
HEADER_RE = re.compile(
    r"(?:Laws\s+of\s+the\s+Game|Reglas\s+de\s+Juego)\s*\d{4}\s*/\s*\d{2}\s*\|\s*(?P<s>[^\n]{2,80})",
    re.I,
)
# Título de regla en el cuerpo: "Regla 11 – El fuera de juego" / "Law 11 - Offside"
LAW_RE = re.compile(
    r"^\s*(?P<w>Law|Regla|Ley)\s+(?P<n>\d{1,2})\s*[–—:|-]\s*(?P<t>\S[^\n]{2,70})$",
    re.I | re.M,
)
PAGE_NUM_RE = re.compile(r"^\s*\d{1,3}\s*$")
LIGATURES = {"ﬁ": "fi", "ﬂ": "fl", "­": "", " ": " "}


def read_raw_pages(path):
    """Devuelve el texto crudo de cada página del PDF."""
    reader = PdfReader(str(path))
    pages = []
    for page in reader.pages:
        try:
            if config.EXTRACT_MODE == "layout":
                txt = page.extract_text(extraction_mode="layout")
            else:
                txt = page.extract_text()
        except Exception as e:  # una página dañada no debe tumbar toda la ingesta
            print(f"  aviso: no se pudo leer una página ({e})")
            txt = ""
        txt = txt or ""
        for k, v in LIGATURES.items():
            txt = txt.replace(k, v)
        pages.append(txt)
    return pages


def _norm_line(line):
    return re.sub(r"\s+", " ", line).strip()


def _label(s):
    """Limpia la etiqueta de sección capturada del encabezado."""
    s = re.sub(r"\s+", " ", s).strip(" |")
    if re.fullmatch(r"(?i)(law|regla|ley)\s+\d{1,2}", s):
        return s
    return re.sub(r"\s+\d{1,3}$", "", s).strip()  # quita el nº de página pegado al final


def detect_section(raw, previous):
    """Sección de la página: encabezado corrido > título de regla > la de la página anterior."""
    m = HEADER_RE.search(raw)
    if m:
        return _label(m.group("s")) or previous
    laws = list(LAW_RE.finditer(raw))
    if 1 <= len(laws) <= 3:  # más de 3 = índice, no una regla
        m = laws[0]
        return f"{m.group('w').title()} {m.group('n')} – {m.group('t').strip()}"
    return previous


def _bordes(raw):
    """Líneas de los bordes de la página (2 primeras y 2 últimas): ahí viven encabezados y pies."""
    ls = [_norm_line(l) for l in raw.splitlines() if _norm_line(l)]
    return set(ls[:2] + ls[-2:])


def clean_pages(raws):
    """Quita encabezados/pies repetidos y números de página, une guiones y líneas partidas."""
    n = len(raws)
    counts = Counter()
    for raw in raws:
        counts.update(_bordes(raw))
    repetidas = set()
    if n >= 10:  # una línea corta de los bordes presente en >40 % de las páginas es encabezado o pie
        repetidas = {l for l, c in counts.items() if c > 0.4 * n and len(l) < 90}

    limpias = []
    for raw in raws:
        bordes = _bordes(raw)
        lines = []
        for l in raw.splitlines():
            ln = _norm_line(l)
            if not ln:
                lines.append("")
            elif PAGE_NUM_RE.match(ln) or HEADER_RE.search(ln) or (ln in repetidas and ln in bordes):
                continue
            else:
                lines.append(ln)
        text = "\n".join(lines)
        text = re.sub(r"(?<=[a-záéíóúñ])-\n(?=[a-záéíóúñ])", "", text)  # palabra partida con guion
        text = re.sub(r"\s*\n\s*", " ", text)                           # une líneas partidas
        text = re.sub(r" {2,}", " ", text).strip()
        limpias.append(text)
    return limpias


def load_pages(path):
    """Lista de páginas: {pagina (1 = primera del PDF), seccion, texto}."""
    raws = read_raw_pages(path)
    limpias = clean_pages(raws)
    pages, seccion = [], None
    for i, (raw, texto) in enumerate(zip(raws, limpias), start=1):
        seccion = detect_section(raw, seccion)
        pages.append({"pagina": i, "seccion": seccion, "texto": texto})
    return pages
