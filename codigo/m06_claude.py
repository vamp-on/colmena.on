import anthropic

from claude_cliente import preguntar, texto

SISTEMA = "Eres tutor de programación. Contesta en español, en 3 frases como máximo."
historial = []

while True:
    pregunta = input("\nTú (Enter para salir): ").strip()
    if not pregunta:
        break
    historial.append({"role": "user", "content": pregunta})
    try:
        respuesta = preguntar(historial, system=SISTEMA)
    except anthropic.APIConnectionError:
        print("No hay conexión. ¿Está abierto Ollama?")
        break
    except anthropic.APIStatusError as e:
        print("La API devolvió un error:", e.status_code, e.message)
        break
    print("IA:", texto(respuesta))
    # La API no recuerda nada: hay que reenviar toda la conversación.
    historial.append({"role": "assistant", "content": respuesta.content})
    print(f"(entrada {respuesta.usage.input_tokens} tokens, salida {respuesta.usage.output_tokens})")
