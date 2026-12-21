import json

from openai_cliente import EXTRA, MODELO, cliente


def dias_para_examen(materia: str) -> str:
    fechas = {"anatomia": "faltan 12 días", "bases": "faltan 20 días"}  # datos de práctica
    return fechas.get(materia.lower(), "no tengo esa materia")


HERRAMIENTAS = [{
    "type": "function",
    "name": "dias_para_examen",
    "description": "Dice cuántos días faltan para el examen de una materia.",
    "parameters": {
        "type": "object",
        "properties": {"materia": {"type": "string", "description": "anatomia o bases"}},
        "required": ["materia"],
        "additionalProperties": False,
    },
    "strict": True,
}]

entrada = [{"role": "user", "content": "¿Cuánto falta para mi examen de anatomia?"}]

for _ in range(5):  # tope de vueltas: nunca un while True sin salida
    r = cliente.responses.create(model=MODELO, input=entrada, tools=HERRAMIENTAS, **EXTRA)
    llamadas = [i for i in r.output if i.type == "function_call"]
    if not llamadas:
        print(r.output_text)
        break
    entrada += r.output
    for llamada in llamadas:
        resultado = dias_para_examen(**json.loads(llamada.arguments))
        print("herramienta:", llamada.name, llamada.arguments, "->", resultado)
        entrada.append({"type": "function_call_output", "call_id": llamada.call_id, "output": resultado})
