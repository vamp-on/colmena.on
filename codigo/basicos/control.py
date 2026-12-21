def clasificar(temperatura):
    """Ejercicio de programación; no sirve para decidir nada clínico."""
    if temperatura >= 38:
        return "alta"
    elif temperatura >= 37.3:
        return "en observación"
    return "normal"


for t in [36.5, 37.4, 38.2]:
    print(t, "->", clasificar(t))

intentos = 3
while intentos > 0:
    print("quedan", intentos)
    intentos -= 1
