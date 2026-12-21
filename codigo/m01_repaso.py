import json
from pathlib import Path

ARCHIVO = Path("temas.json")


def cargar():
    """Lee la lista de temas. Si todavía no existe el archivo, empieza vacía."""
    if not ARCHIVO.exists():
        return []
    return json.loads(ARCHIVO.read_text(encoding="utf-8"))


def guardar(temas):
    ARCHIVO.write_text(json.dumps(temas, ensure_ascii=False, indent=2), encoding="utf-8")


def pendientes(temas):
    return [t for t in temas if not t["repasado"]]


def main():
    temas = cargar()
    while True:
        opcion = input("\n1) agregar  2) ver pendientes  3) marcar  4) salir: ").strip()
        if opcion == "1":
            temas.append({"tema": input("Tema: "), "repasado": False})
        elif opcion == "2":
            for i, t in enumerate(pendientes(temas), start=1):
                print(i, t["tema"])
        elif opcion == "3":
            try:
                numero = int(input("Número del pendiente: "))
                if numero < 1:
                    raise IndexError
                pendientes(temas)[numero - 1]["repasado"] = True
            except (ValueError, IndexError):
                print("Ese número no existe.")
        elif opcion == "4":
            break
        guardar(temas)


if __name__ == "__main__":
    main()
