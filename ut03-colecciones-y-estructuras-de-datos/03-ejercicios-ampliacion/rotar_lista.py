# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que rote una lista k posiciones a la derecha con slicing.
# Si k es mayor que la longitud, se usa el resto: rotar 7 una lista de 5 es rotar 2.

# Definimos una función que rota la lista
def rotar(lista, k):
    """Devuelve una lista nueva rotada k posiciones a la derecha."""
    if not lista:
        return []
    k %= len(lista)
    return lista[-k:] + lista[:-k] if k else lista[:]  # Con k = 0, lista[-0:] sería la lista entera


# Probamos con varios casos
for lista, k in [([1, 2, 3, 4, 5], 2), ([1, 2, 3, 4, 5], 7), ([1, 2, 3], 0), ([], 3)]:
    print(f"{lista} rotada {k} -> {rotar(lista, k)}")

# Comprobaciones
assert rotar([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
assert rotar([1, 2, 3, 4, 5], 7) == [4, 5, 1, 2, 3]
assert rotar([1, 2, 3], 0) == [1, 2, 3]
assert rotar([1, 2, 3], -1) == [2, 3, 1]  # Un k negativo rota a la izquierda
assert rotar([], 3) == []
print("Todas las comprobaciones correctas")
