# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que calcule la multa por exceso de velocidad: hasta 20 km/h por encima, 100 € y
# 0 puntos; hasta 40, 300 € y 2 puntos; hasta 60, 500 € y 4 puntos; más de 60, 600 € y 6 puntos.

# Definimos una función que devuelve multa y puntos
def multa(velocidad, limite):
    """Devuelve una tupla (euros, puntos)."""
    exceso = velocidad - limite
    if exceso <= 0:
        return 0, 0
    elif exceso <= 20:
        return 100, 0
    elif exceso <= 40:
        return 300, 2
    elif exceso <= 60:
        return 500, 4
    return 600, 6


# Probamos con varios casos
for v, lim in [(50, 50), (65, 50), (150, 120), (200, 120)]:
    print(f"{v} km/h en vía de {lim} -> {multa(v, lim)}")

# Comprobaciones
assert multa(50, 50) == (0, 0)
assert multa(65, 50) == (100, 0)
assert multa(150, 120) == (300, 2)
assert multa(175, 120) == (500, 4)
assert multa(200, 120) == (600, 6)
print("Todas las comprobaciones correctas")
