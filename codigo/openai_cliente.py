import os

from openai import OpenAI

NUBE = os.getenv("USAR_NUBE") == "1"
MODELO = "gpt-6-luna" if NUBE else "qwen3.5:2b"

if NUBE:
    cliente = OpenAI()  # lee OPENAI_API_KEY del entorno
    EXTRA = {}
else:
    cliente = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    EXTRA = {"reasoning": {"effort": "none"}}  # respuestas rápidas en local
