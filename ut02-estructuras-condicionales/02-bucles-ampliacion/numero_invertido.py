# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que dé la vuelta a las cifras de un número con un bucle y busque los números
# de cuatro cifras que son múltiplo exacto de su inverso (sin contar los capicúas ni los que acaban en 0).

# Definimos una función que invierte las cifras
def invertir(n):
    """Devuelve n con las cifras al revés."""
    resultado = 0
    while n > 0:
        resultado = resultado * 10 + n % 10
        n //= 10
    return resultado


# Buscamos los números curiosos
curiosos = [n for n in range(1000, 10000)
            if n % 10 != 0 and n != invertir(n) and n % invertir(n) == 0]
print(f"Múltiplos de su inverso: {curiosos}")

# Comprobaciones
assert invertir(123) == 321 and invertir(1200) == 21
assert curiosos == [8712, 9801]  # 8712 = 4 * 2178 y 9801 = 9 * 1089
print("Todas las comprobaciones correctas")
