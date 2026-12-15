# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que diga si un número es un cuadrado perfecto con un bucle,
# y compruébalo con math.isqrt, que da la raíz entera sin errores de decimales.

# Importamos el módulo math
import math


# Definimos una función con un bucle
def es_cuadrado(n):
    """Devuelve True si n es un cuadrado perfecto."""
    i = 0
    while i * i < n:
        i += 1
    return i * i == n


# Probamos con varios casos
for n in [0, 16, 15, 144]:
    print(f"{n} -> {es_cuadrado(n)}")

# Comprobaciones
for n in range(2000):
    assert es_cuadrado(n) == (math.isqrt(n) ** 2 == n)
print("Todas las comprobaciones correctas")
