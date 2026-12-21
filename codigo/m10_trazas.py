import json
import time
import uuid
from datetime import datetime, timezone

from claude_cliente import MODELO, preguntar, texto

ARCHIVO = "trazas.jsonl"


def llamar_con_traza(mensajes, traza_id, **extra):
    inicio = time.perf_counter()
    registro = {
        "traza": traza_id,
        "cuando": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "modelo": MODELO,
    }
    try:
        r = preguntar(mensajes, **extra)
        registro |= {
            "ok": True,
            "tokens_entrada": r.usage.input_tokens,
            "tokens_salida": r.usage.output_tokens,
            "motivo_fin": r.stop_reason,
        }
        return r
    except Exception as e:
        registro |= {"ok": False, "error": type(e).__name__}
        raise
    finally:
        registro["segundos"] = round(time.perf_counter() - inicio, 2)
        with open(ARCHIVO, "a", encoding="utf-8") as f:
            f.write(json.dumps(registro, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    traza = uuid.uuid4().hex[:8]
    r = llamar_con_traza([{"role": "user", "content": "¿Qué es un token? Una frase."}], traza)
    print(texto(r))
    print(open(ARCHIVO, encoding="utf-8").read())
