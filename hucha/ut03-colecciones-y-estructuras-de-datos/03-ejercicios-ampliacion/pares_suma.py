# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que encuentre todas las parejas de números de una lista que suman un objetivo.
# Recorre la lista una sola vez guardando en un conjunto los números ya vistos.

# Definimos una función que busca las parejas
def parejas(numeros, objetivo):
    """Devuelve una lista ordenada de tuplas (menor, mayor) que suman el objetivo."""
    vistos, encontradas = set(), set()
    for n in numeros:
        if objetivo - n in vistos:  # Si ya vimos su complemento, tenemos pareja
            encontradas.add((min(n, objetivo - n), max(n, objetivo - n)))
        vistos.add(n)
    return sorted(encontradas)


# Probamos con un caso
numeros = [2, 7, 4, 5, 3, 6, 1]
print(f"Parejas que suman 8 en {numeros}: {parejas(numeros, 8)}")

# Comprobaciones
assert parejas(numeros, 8) == [(1, 7), (2, 6), (3, 5)]
assert parejas([4, 4], 8) == [(4, 4)]
assert parejas([1, 2], 10) == []
print("Todas las comprobaciones correctas")
