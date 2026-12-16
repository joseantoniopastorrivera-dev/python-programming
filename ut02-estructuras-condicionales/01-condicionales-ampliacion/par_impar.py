# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que diga si un número es par o impar, también con negativos.
# En Python, -3 % 2 vale 1, así que la comprobación funciona igual.

# Definimos una función que clasifica el número
def par_impar(n):
    """Devuelve "par" o "impar"."""
    if n % 2 == 0:
        return "par"
    else:
        return "impar"


# Probamos con varios casos
for n in [4, 7, 0, -3]:
    print(f"{n} -> {par_impar(n)}")

# Comprobaciones
assert par_impar(4) == "par" and par_impar(0) == "par"
assert par_impar(7) == "impar" and par_impar(-3) == "impar"
print("Todas las comprobaciones correctas")
