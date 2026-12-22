# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que calcule el máximo común divisor con el algoritmo de Euclides y, con él,
# el mínimo común múltiplo. Compáralos con math.gcd y math.lcm.

# Importamos el módulo math
import math


# Definimos una función con el algoritmo de Euclides
def mcd(a, b):
    """Devuelve el MCD de a y b."""
    while b != 0:
        a, b = b, a % b  # Asignación múltiple: no hace falta variable auxiliar
    return a


# Definimos el mínimo común múltiplo a partir del MCD
def mcm(a, b):
    """Devuelve el MCM de a y b."""
    return a * b // mcd(a, b)


# Probamos con varios casos
casos = [(48, 18), (17, 5), (100, 75), (12, 12)]
for a, b in casos:
    print(f"mcd({a}, {b}) = {mcd(a, b)}, mcm = {mcm(a, b)}")

# Comprobaciones
for a, b in casos:
    assert mcd(a, b) == math.gcd(a, b) and mcm(a, b) == math.lcm(a, b)
print("Todas las comprobaciones correctas")
