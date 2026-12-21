import openai

from openai_cliente import EXTRA, MODELO, cliente

try:
    respuesta = cliente.responses.create(
        model=MODELO,
        instructions="Contesta en español y en una sola frase.",
        input="¿Para qué sirve una base de datos?",
        **EXTRA,
    )
    print(respuesta.output_text)
    print("tokens:", respuesta.usage.input_tokens, "de entrada,", respuesta.usage.output_tokens, "de salida")
except openai.APIConnectionError:
    print("No hay conexión. ¿Está abierto Ollama?")
except openai.APIStatusError as e:
    print("La API devolvió un error:", e.status_code)
