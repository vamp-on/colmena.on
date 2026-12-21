from m09_agente import agente

# Cada caso: una pregunta y algo que la respuesta buena debe contener.
CASOS = [
    ("¿Qué puerto usa HTTPS según mis apuntes?", "443"),
    ("¿Qué puerto usa SSH según mis apuntes?", "22"),
    ("¿Con qué símbolos se crea un diccionario en Python según mis apuntes?", "llaves"),
]
REPETICIONES = 2

aciertos = total = 0
for pregunta, esperado in CASOS:
    bien = sum(esperado in agente(pregunta, registrar=lambda _: None).lower() for _ in range(REPETICIONES))
    print(f"{bien}/{REPETICIONES}  {pregunta}")
    aciertos += bien
    total += REPETICIONES

print(f"\nAciertos: {aciertos}/{total}")
