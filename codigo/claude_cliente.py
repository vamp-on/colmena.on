"""Un solo lugar para decidir: modelo local gratis (Ollama) o Claude de pago."""
import os

import anthropic

NUBE = os.getenv("USAR_NUBE") == "1"
MODELO = "claude-opus-5-5" if NUBE else "qwen3.5:2b"

if NUBE:
    cliente = anthropic.Anthropic()  # toma la credencial de tu sesión o del entorno
else:
    cliente = anthropic.Anthropic(base_url="http://localhost:11434", api_key="ollama")


def preguntar(mensajes, **extra):
    if NUBE:
        # Si el modelo rechaza la petición, la API la reintenta con otro modelo.
        return cliente.beta.messages.create(
            model=MODELO, max_tokens=16000, messages=mensajes,
            betas=["server-side-fallback-2026-07-01"], fallbacks="default", **extra,
        )
    return cliente.messages.create(
        model=MODELO, max_tokens=1000, messages=mensajes,
        thinking={"type": "disabled"}, **extra,
    )


def texto(respuesta):
    if respuesta.stop_reason == "refusal":
        return "(el modelo no quiso contestar)"
    return "".join(b.text for b in respuesta.content if b.type == "text")
