# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que separe una lista en pares e impares con comprensiones y diga cuántos hay de cada.

# Definimos una función que separa la lista
def separar(numeros):
    """Devuelve una tupla (pares, impares)."""
    pares = [n for n in numeros if n % 2 == 0]
    impares = [n for n in numeros if n % 2 != 0]
    return pares, impares


# Probamos con un caso
numeros = [1, 2, 3, 4, 5, -6, 0, -7]
pares, impares = separar(numeros)
print(f"Pares ({len(pares)}): {pares}\nImpares ({len(impares)}): {impares}")

# Comprobaciones
assert pares == [2, 4, -6, 0]
assert impares == [1, 3, 5, -7]
assert separar([]) == ([], [])
print("Todas las comprobaciones correctas")
