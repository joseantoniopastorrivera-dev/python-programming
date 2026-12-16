# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que calcule base elevado a exponente sin usar ** con la potencia rápida:
# si el exponente es par, a^e = (a^2)^(e/2), así se dan muchas menos vueltas.

# Definimos una función con la potencia rápida
def potencia(base, exp):
    """Devuelve base ** exp para exponentes enteros no negativos."""
    resultado = 1
    while exp > 0:
        if exp % 2 == 1:
            resultado *= base
        base *= base
        exp //= 2
    return resultado


# Probamos con varios casos
for b, e in [(2, 10), (3, 5), (5, 0), (2, 100)]:
    print(f"{b}^{e} = {potencia(b, e)}")

# Comprobaciones
for b in range(-3, 6):
    for e in range(12):
        assert potencia(b, e) == b ** e
assert potencia(2, 100) == 2 ** 100
print("Todas las comprobaciones correctas")
