# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que encuentre los números de Armstrong menores de 10.000: los que son iguales a la
# suma de sus cifras elevadas al número de cifras. Por ejemplo, 153 = 1^3 + 5^3 + 3^3.

# Definimos una función que comprueba el número
def es_armstrong(n):
    """Devuelve True si n es un número de Armstrong."""
    cifras = str(n)
    return n == sum(int(c) ** len(cifras) for c in cifras)


# Buscamos todos hasta 10.000
armstrong = [n for n in range(1, 10000) if es_armstrong(n)]
print(f"Números de Armstrong hasta 10.000: {armstrong}")

# Comprobaciones
assert armstrong == [1, 2, 3, 4, 5, 6, 7, 8, 9, 153, 370, 371, 407, 1634, 8208, 9474]
print("Todas las comprobaciones correctas")
