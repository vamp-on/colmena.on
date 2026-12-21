import os
import re
import sqlite3
from pathlib import Path

from claude_cliente import preguntar, texto

USAR_EMBEDDINGS = os.getenv("USAR_EMBEDDINGS") == "1"


def fragmentos():
    for ruta in sorted(Path("apuntes").glob("*.txt")):
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            if linea.strip():
                yield ruta.name, linea.strip()


def por_palabras(pregunta, k=3):
    """Búsqueda de texto completo de SQLite (FTS5). No descarga nada."""
    con = sqlite3.connect(":memory:")
    con.execute("CREATE VIRTUAL TABLE t USING fts5(archivo, texto, tokenize='unicode61 remove_diacritics 2')")
    con.executemany("INSERT INTO t VALUES (?, ?)", fragmentos())
    palabras = [p for p in re.findall(r"\w+", pregunta) if len(p) > 3]
    if not palabras:
        return []
    consulta = " OR ".join(f'"{p}"' for p in palabras)
    return con.execute(
        "SELECT archivo, texto FROM t WHERE t MATCH ? ORDER BY rank LIMIT ?", (consulta, k)
    ).fetchall()


def por_significado(pregunta, k=3):
    """Embeddings locales. Antes: ollama pull embeddinggemma"""
    from openai import OpenAI

    cliente = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

    def vectores(textos):
        r = cliente.embeddings.create(model="embeddinggemma", input=textos)
        return [d.embedding for d in r.data]

    def parecido(a, b):  # similitud coseno
        punto = sum(x * y for x, y in zip(a, b))
        return punto / (sum(x * x for x in a) ** 0.5 * sum(y * y for y in b) ** 0.5)

    partes = list(fragmentos())
    v_pregunta = vectores([pregunta])[0]
    v_partes = vectores([t for _, t in partes])
    orden = sorted(zip(partes, v_partes), key=lambda par: parecido(v_pregunta, par[1]), reverse=True)
    return [parte for parte, _ in orden[:k]]


def responder(pregunta):
    buscar = por_significado if USAR_EMBEDDINGS else por_palabras
    encontrados = buscar(pregunta)
    if not encontrados:
        return "No encontré nada en tus apuntes."
    contexto = "\n".join(f"[{archivo}] {t}" for archivo, t in encontrados)
    mensaje = (
        "Contesta solo con los apuntes de abajo y di de qué archivo salió. "
        "Si la respuesta no está, di que no está.\n\n"
        f"<apuntes>\n{contexto}\n</apuntes>\n\nPregunta: {pregunta}"
    )
    return texto(preguntar([{"role": "user", "content": mensaje}]))


if __name__ == "__main__":
    pregunta = "¿Qué puerto usa HTTPS?"
    print(por_palabras(pregunta))
    print(responder(pregunta))
