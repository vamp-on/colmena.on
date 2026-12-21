from dataclasses import dataclass


@dataclass
class Tema:
    nombre: str
    repasado: bool = False

    def marcar(self):
        self.repasado = True


t = Tema("Diccionarios")
print(t)
t.marcar()
print(t)
