# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que pase un número binario (texto) a decimal recorriendo sus cifras:
# en cada paso se multiplica lo acumulado por 2 y se suma la cifra.

# Definimos una función que pasa a decimal
def a_decimal(bits):
    """Devuelve el valor decimal de la cadena binaria."""
    valor = 0
    for b in bits:
        valor = valor * 2 + int(b)
    return valor


# Probamos con varios casos
for bits in ["0", "1011", "11111111", "100000"]:
    print(f"{bits} -> {a_decimal(bits)}")

# Comprobaciones: int(texto, 2) interpreta el texto en base 2
for bits in ["0", "1", "1011", "11111111", "100000", "1" * 40]:
    assert a_decimal(bits) == int(bits, 2)
print("Todas las comprobaciones correctas")
