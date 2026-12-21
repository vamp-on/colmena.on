temas = ["variables", "listas", "funciones"]   # lista: en orden
temas.append("archivos")
print(temas[0], temas[-1], len(temas))

horas = {"anatomia": 4, "redes": 2}            # diccionario: clave -> valor
horas["python"] = 5
print(horas["redes"], horas.get("quimica", 0))

for materia, h in horas.items():
    print(materia, h)

largos = [t for t in temas if len(t) > 6]      # lista por comprensión
print(largos)
