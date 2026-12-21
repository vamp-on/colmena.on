from anthropic import beta_tool

from claude_cliente import MODELO, NUBE, cliente, texto


@beta_tool
def dias_para_examen(materia: str) -> str:
    """Dice cuántos días faltan para el examen de una materia.

    Args:
        materia: anatomia o bases.
    """
    fechas = {"anatomia": "faltan 12 días", "bases": "faltan 20 días"}  # datos de práctica
    return fechas.get(materia.lower(), "no tengo esa materia")


extra = {} if NUBE else {"thinking": {"type": "disabled"}}

runner = cliente.beta.messages.tool_runner(
    model=MODELO,
    max_tokens=1000,
    max_iterations=5,
    tools=[dias_para_examen],
    messages=[{"role": "user", "content": "Usa la herramienta: ¿cuánto falta para mi examen de anatomia?"}],
    **extra,
)

for mensaje in runner:
    for bloque in mensaje.content:
        if bloque.type == "tool_use":
            print("herramienta:", bloque.name, bloque.input)
    if mensaje.stop_reason != "tool_use":
        print(texto(mensaje))
