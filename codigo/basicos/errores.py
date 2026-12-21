def pedir_numero(texto):
    try:
        return int(texto)
    except ValueError:
        print(f"'{texto}' no es un número entero")
        return None


print(pedir_numero("42"))
print(pedir_numero("cuarenta"))
