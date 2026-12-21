from claude_cliente import MODELO, NUBE, cliente

extra = {} if NUBE else {"thinking": {"type": "disabled"}}

with cliente.messages.stream(
    model=MODELO,
    max_tokens=1000,
    messages=[{"role": "user", "content": "Explica en 3 frases qué es un SDK."}],
    **extra,
) as flujo:
    for pedazo in flujo.text_stream:
        print(pedazo, end="", flush=True)
    final = flujo.get_final_message()

print(f"\n\nmotivo de fin: {final.stop_reason} | tokens de salida: {final.usage.output_tokens}")
