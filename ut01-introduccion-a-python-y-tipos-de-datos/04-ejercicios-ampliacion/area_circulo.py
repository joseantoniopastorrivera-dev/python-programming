# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que calcule el área y el perímetro de un círculo usando math.pi.

# Importamos el módulo math
import math


# Definimos una función que devuelve las dos medidas
def circulo(radio):
    """Devuelve una tupla (área, perímetro)."""
    return math.pi * radio ** 2, 2 * math.pi * radio  # ** es la potencia


# Probamos con varios casos
for r in [1, 2.5, 0]:
    area, perimetro = circulo(r)
    print(f"Radio {r}: área {area:.2f}, perímetro {perimetro:.2f}")

# Comprobaciones: con decimales usamos math.isclose en lugar de ==
assert math.isclose(circulo(1)[0], math.pi)
assert math.isclose(circulo(2.5)[1], 5 * math.pi)
assert circulo(0) == (0, 0)
print("Todas las comprobaciones correctas")
