# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa con la conjetura de Collatz: si el número es par se divide entre 2 y si es impar
# se multiplica por 3 y se suma 1, hasta llegar a 1. Muestra la secuencia de 6 y busca el número
# menor de 1000 con la secuencia más larga.

# Definimos una función que genera la secuencia
def secuencia(n):
    """Devuelve la lista de valores hasta llegar a 1."""
    valores = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        valores.append(n)
    return valores


# Mostramos una secuencia y buscamos la más larga
print(f"Secuencia de 6: {secuencia(6)}")
mas_larga = max(range(1, 1000), key=lambda n: len(secuencia(n)))  # key indica qué comparar
print(f"Menor de 1000 con la secuencia más larga: {mas_larga} ({len(secuencia(mas_larga))} valores)")

# Comprobaciones
assert secuencia(6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]
assert len(secuencia(27)) == 112
assert mas_larga == 871
print("Todas las comprobaciones correctas")
