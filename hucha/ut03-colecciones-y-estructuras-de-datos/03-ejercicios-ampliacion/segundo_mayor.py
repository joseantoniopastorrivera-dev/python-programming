# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que encuentre el segundo valor más grande de una lista, sin contar repetidos.
# Si no existe (todos iguales o un solo valor), devuelve None.

# Definimos una función que busca el segundo mayor
def segundo_mayor(numeros):
    """Devuelve el segundo mayor valor distinto o None."""
    distintos = sorted(set(numeros), reverse=True)  # set quita repetidos y sorted los ordena
    return distintos[1] if len(distintos) > 1 else None


# Probamos con varios casos
for lista in [[3, 9, 7, 9], [5, 5], [1, 2], [4]]:
    print(f"{lista} -> {segundo_mayor(lista)}")

# Comprobaciones
assert segundo_mayor([3, 9, 7, 9]) == 7
assert segundo_mayor([5, 5]) is None  # Con None se compara con is
assert segundo_mayor([-1, -5, -3]) == -3
print("Todas las comprobaciones correctas")
