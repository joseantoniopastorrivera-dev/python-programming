# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que calcule el factorial de un número con un bucle for y lo compare con
# math.factorial. En Python los enteros no se desbordan: 30! sale entero.

# Importamos el módulo math
import math


# Definimos una función que calcula el factorial
def factorial(n):
    """Devuelve n! con un bucle."""
    resultado = 1
    for i in range(2, n + 1):  # range no incluye el final, por eso n + 1
        resultado *= i
    return resultado


# Probamos con varios casos
for n in [0, 5, 10, 30]:
    print(f"{n}! = {factorial(n)}")

# Comprobaciones
for n in range(40):
    assert factorial(n) == math.factorial(n)
print("Todas las comprobaciones correctas")
