# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que diga si un número es positivo, negativo o cero.

# Definimos una función que devuelve el signo
def signo(n):
    """Devuelve "positivo", "negativo" o "cero"."""
    if n > 0:
        return "positivo"
    elif n < 0:
        return "negativo"
    return "cero"  # Si no es mayor ni menor que 0, solo puede ser 0


# Probamos con varios casos
for n in [5, -2.5, 0]:
    print(f"{n} -> {signo(n)}")

# Comprobaciones
assert signo(5) == "positivo"
assert signo(-2.5) == "negativo"
assert signo(0) == "cero"
print("Todas las comprobaciones correctas")
