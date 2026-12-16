# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que diga si una frase es palíndroma, sin tener en cuenta espacios ni mayúsculas.
# Por ejemplo, "Anita lava la tina".

# Definimos una función que limpia la frase y la compara con su reverso
def es_palindromo(frase):
    """Devuelve True si la frase se lee igual al revés."""
    limpia = frase.replace(" ", "").lower()
    return limpia == limpia[::-1]


# Probamos con varios casos
for frase in ["Anita lava la tina", "hola", "A ti no bonita"]:
    print(f"{frase!r} -> {es_palindromo(frase)}")

# Comprobaciones
assert es_palindromo("Anita lava la tina")
assert not es_palindromo("hola")
assert es_palindromo("")  # La cadena vacía se lee igual en los dos sentidos
assert es_palindromo("A ti no bonita")
print("Todas las comprobaciones correctas")
