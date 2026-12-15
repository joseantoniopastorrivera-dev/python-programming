# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que calcule la distancia entre dos puntos con la fórmula de Pitágoras
# y compruebe que da lo mismo que math.dist.

# Importamos el módulo math
import math


# Definimos una función con la fórmula
def distancia(p, q):
    """Devuelve la distancia entre los puntos p y q, que son tuplas (x, y)."""
    return math.sqrt((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)


# Probamos con varios casos
casos = [((0, 0), (3, 4)), ((1, 1), (1, 1)), ((-1, -1), (2, 3))]
for p, q in casos:
    print(f"{p} a {q} -> {distancia(p, q)}")

# Comprobaciones
for p, q in casos:
    assert math.isclose(distancia(p, q), math.dist(p, q))
assert distancia((0, 0), (3, 4)) == 5
print("Todas las comprobaciones correctas")
