# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que encuentre los números de Harshad entre 10 y 50: los que son divisibles
# entre la suma de sus cifras. Por ejemplo, 18 lo es porque 1 + 8 = 9 y 18 es divisible entre 9.

# Definimos una función que comprueba el número
def es_harshad(n):
    """Devuelve True si n es divisible entre la suma de sus cifras."""
    return n % sum(int(c) for c in str(n)) == 0


# Buscamos los de 10 a 50
harshad = [n for n in range(10, 51) if es_harshad(n)]
print(f"Harshad entre 10 y 50: {harshad}")

# Comprobaciones
assert harshad == [10, 12, 18, 20, 21, 24, 27, 30, 36, 40, 42, 45, 48, 50]
assert es_harshad(1729) and not es_harshad(19)
print("Todas las comprobaciones correctas")
