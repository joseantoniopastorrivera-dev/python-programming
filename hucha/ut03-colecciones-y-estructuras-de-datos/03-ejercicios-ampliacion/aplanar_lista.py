# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que convierta una lista de listas en una sola lista, con dos bucles
# y con una comprensión de lista.

# Definimos una función con bucles
def aplanar(listas):
    """Devuelve todos los elementos de las sublistas en una sola lista."""
    resultado = []
    for sublista in listas:
        resultado.extend(sublista)  # extend añade todos los elementos, append añadiría la lista entera
    return resultado


# Probamos con un caso
matriz = [[1, 2], [3], [], [4, 5, 6]]
print(f"{matriz} -> {aplanar(matriz)}")

# Comprobaciones: en la comprensión los for van en el mismo orden que en los bucles
assert aplanar(matriz) == [x for fila in matriz for x in fila] == [1, 2, 3, 4, 5, 6]
assert aplanar([]) == []
print("Todas las comprobaciones correctas")
