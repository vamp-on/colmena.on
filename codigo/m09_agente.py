from pathlib import Path

from claude_cliente import preguntar, texto

CARPETA = Path("apuntes").resolve()
MAX_VUELTAS = 6


def listar_apuntes() -> str:
    return "\n".join(sorted(p.name for p in CARPETA.glob("*.txt"))) or "(no hay apuntes)"


def leer_apunte(nombre: str) -> str:
    ruta = (CARPETA / nombre).resolve()
    if not ruta.is_relative_to(CARPETA) or not ruta.is_file():
        return "Error: ese apunte no existe. Usa listar_apuntes."
    return ruta.read_text(encoding="utf-8")[:4000]


FUNCIONES = {"listar_apuntes": listar_apuntes, "leer_apunte": leer_apunte}
HERRAMIENTAS = [
    {
        "name": "listar_apuntes",
        "description": "Lista los archivos de apuntes disponibles.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "leer_apunte",
        "description": "Lee un apunte. Úsala antes de contestar sobre su contenido.",
        "input_schema": {
            "type": "object",
            "properties": {"nombre": {"type": "string", "description": "Ejemplo: redes.txt"}},
            "required": ["nombre"],
        },
    },
]
SISTEMA = "Contesta en español usando solo los apuntes. Si no está en ellos, dilo."


def ejecutar(nombre, datos):
    try:
        return FUNCIONES[nombre](**datos), False
    except Exception as e:  # el error regresa al modelo para que corrija
        return f"Error: {e}", True


def agente(pregunta, registrar=print):
    mensajes = [{"role": "user", "content": pregunta}]
    for vuelta in range(1, MAX_VUELTAS + 1):
        r = preguntar(mensajes, system=SISTEMA, tools=HERRAMIENTAS)
        usos = [b for b in r.content if b.type == "tool_use"]
        if not usos:
            return texto(r)
        mensajes.append({"role": "assistant", "content": r.content})
        resultados = []
        for uso in usos:
            salida, error = ejecutar(uso.name, uso.input)
            registrar(f"vuelta {vuelta}: {uso.name}({uso.input})")
            resultados.append(
                {"type": "tool_result", "tool_use_id": uso.id, "content": salida, "is_error": error}
            )
        mensajes.append({"role": "user", "content": resultados})
    return "Me detuve: demasiadas vueltas."


if __name__ == "__main__":
    print(agente("Lee mis apuntes y dime qué puerto usa HTTPS."))
