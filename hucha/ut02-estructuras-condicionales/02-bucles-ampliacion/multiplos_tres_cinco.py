# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que sume los múltiplos de 3 o de 5 menores que un número con un bucle,
# y otra vez con sum y range para comprobarlo.

# Definimos una función con un bucle
def suma_multiplos(limite):
    """Devuelve la suma de los múltiplos de 3 o 5 menores que limite."""
    suma = 0
    for i in range(limite):
        if i % 3 == 0 or i % 5 == 0:
            suma += i
    return suma


# Probamos con varios casos
for limite in [10, 16, 1000]:
    print(f"Por debajo de {limite}: {suma_multiplos(limite)}")

# Comprobaciones: los múltiplos de 15 se suman en los dos range, así que los restamos una vez
for limite in [1, 10, 16, 1000]:
    esperado = sum(range(0, limite, 3)) + sum(range(0, limite, 5)) - sum(range(0, limite, 15))
    assert suma_multiplos(limite) == esperado
assert suma_multiplos(10) == 23
print("Todas las comprobaciones correctas")
