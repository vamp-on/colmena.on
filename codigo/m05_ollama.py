import json
from urllib.request import Request, urlopen

cuerpo = {
    "model": "qwen3.5:2b",
    "messages": [{"role": "user", "content": "Explica en 2 frases qué es una API."}],
    "stream": False,
    "think": False,
    "options": {"temperature": 0.2},
}
peticion = Request(
    "http://localhost:11434/api/chat",
    data=json.dumps(cuerpo).encode(),
    headers={"Content-Type": "application/json"},
)
with urlopen(peticion, timeout=300) as respuesta:
    datos = json.load(respuesta)

print(datos["message"]["content"])
print("tokens de entrada:", datos["prompt_eval_count"], "| de salida:", datos["eval_count"])
