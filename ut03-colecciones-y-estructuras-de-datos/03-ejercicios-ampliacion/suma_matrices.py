# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que sume dos matrices del mismo tamaño (listas de listas) con comprensiones y zip.

# Definimos una función que suma las matrices
def sumar(a, b):
    """Devuelve la matriz suma de a y b."""
    return [[x + y for x, y in zip(fila_a, fila_b)] for fila_a, fila_b in zip(a, b)]  # zip empareja posiciones


# Probamos con un caso
a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]
for fila in sumar(a, b):
    print(fila)

# Comprobaciones
assert sumar(a, b) == [[6, 8], [10, 12]]
assert sumar([[1, 2, 3]], [[-1, 0, 1]]) == [[0, 2, 4]]
print("Todas las comprobaciones correctas")
