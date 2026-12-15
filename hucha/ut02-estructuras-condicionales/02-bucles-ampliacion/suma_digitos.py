# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que sume las cifras de un número con un bucle while (% 10 y // 10)
# y compruebe que da lo mismo que pasándolo a texto.

# Definimos una función que suma las cifras
def suma_cifras(n):
    """Devuelve la suma de las cifras de n."""
    suma = 0
    while n > 0:
        suma += n % 10  # Última cifra
        n //= 10        # Quitamos la última cifra
    return suma


# Probamos con varios casos
for n in [0, 123, 9999, 1005]:
    print(f"{n} -> {suma_cifras(n)}")

# Comprobaciones
for n in [0, 7, 123, 9999, 1005, 987654321]:
    assert suma_cifras(n) == sum(int(c) for c in str(n))
print("Todas las comprobaciones correctas")
