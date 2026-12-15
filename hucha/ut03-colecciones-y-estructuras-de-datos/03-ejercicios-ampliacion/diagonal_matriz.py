# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que sume las dos diagonales de una matriz cuadrada. Si el tamaño es impar,
# el elemento central solo se suma una vez.

# Definimos una función que suma las diagonales
def suma_diagonales(m):
    """Devuelve la suma de la diagonal principal y la secundaria."""
    n = len(m)
    principal = sum(m[i][i] for i in range(n))
    secundaria = sum(m[i][n - 1 - i] for i in range(n))
    centro = m[n // 2][n // 2] if n % 2 == 1 else 0  # Restamos el centro, que está en las dos
    return principal + secundaria - centro


# Probamos con varios casos
for m in [[[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 2], [3, 4]], [[5]]]:
    print(f"{m} -> {suma_diagonales(m)}")

# Comprobaciones
assert suma_diagonales([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 25
assert suma_diagonales([[1, 2], [3, 4]]) == 10
assert suma_diagonales([[5]]) == 5
print("Todas las comprobaciones correctas")
