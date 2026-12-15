# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que pase un número decimal a binario dividiendo entre 2 y guardando los restos,
# y compruebe que da lo mismo que la función bin.

# Definimos una función que pasa a binario
def a_binario(n):
    """Devuelve n en binario como texto."""
    if n == 0:
        return "0"
    bits = ""
    while n > 0:
        bits = str(n % 2) + bits  # Los restos salen al revés, por eso los ponemos delante
        n //= 2
    return bits


# Probamos con varios casos
for n in [0, 5, 255, 1024]:
    print(f"{n} -> {a_binario(n)}")

# Comprobaciones: bin(5) devuelve "0b101", así que quitamos el prefijo
for n in range(300):
    assert a_binario(n) == bin(n)[2:]
print("Todas las comprobaciones correctas")
