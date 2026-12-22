# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que diga si un número es capicúa dándole la vuelta con operaciones aritméticas,
# sin pasarlo a texto, y cuente los capicúas de 1 a 1000.

# Definimos una función que comprueba si es capicúa
def es_capicua(n):
    """Devuelve True si n se lee igual al revés."""
    original, al_reves = n, 0
    while n > 0:
        al_reves = al_reves * 10 + n % 10
        n //= 10
    return al_reves == original


# Contamos los capicúas de 1 a 1000
capicuas = [n for n in range(1, 1001) if es_capicua(n)]
print(f"Hay {len(capicuas)} capicúas hasta 1000; los últimos: {capicuas[-5:]}")

# Comprobaciones
assert es_capicua(12321) and not es_capicua(10)
assert len(capicuas) == 108  # 9 de una cifra, 9 de dos y 90 de tres
assert capicuas == [n for n in range(1, 1001) if str(n) == str(n)[::-1]]
print("Todas las comprobaciones correctas")
