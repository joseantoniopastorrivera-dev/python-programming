# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que mueva todos los ceros de una lista al final sin cambiar el orden
# del resto de elementos.

# Definimos una función que mueve los ceros
def mover_ceros(lista):
    """Devuelve una lista nueva con los ceros al final."""
    sin_ceros = [x for x in lista if x != 0]
    return sin_ceros + [0] * (len(lista) - len(sin_ceros))  # [0] * 3 crea [0, 0, 0]


# Probamos con varios casos
for lista in [[0, 1, 0, 3, 12], [0, 0], [4, 5], []]:
    print(f"{lista} -> {mover_ceros(lista)}")

# Comprobaciones
assert mover_ceros([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
assert mover_ceros([0, 0]) == [0, 0]
assert mover_ceros([4, 5]) == [4, 5]
assert mover_ceros([]) == []
print("Todas las comprobaciones correctas")
