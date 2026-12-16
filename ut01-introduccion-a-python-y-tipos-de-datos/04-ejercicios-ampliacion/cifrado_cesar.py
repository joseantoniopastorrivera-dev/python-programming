# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que cifre un texto con el cifrado César desplazando cada letra n posiciones,
# dando la vuelta al llegar a la z, y que lo descifre. Usa ord (letra a número) y chr (número a letra).

# Definimos una función que cifra
def cifrar(texto, n):
    """Desplaza las letras inglesas n posiciones; el resto se queda igual."""
    resultado = ""
    for c in texto:
        if c.isascii() and c.isalpha():
            base = ord("a") if c.islower() else ord("A")
            resultado += chr(base + (ord(c) - base + n) % 26)  # % 26 da la vuelta al abecedario
        else:
            resultado += c
    return resultado


# Probamos con varios casos
for texto, n in [("abc", 1), ("xyz", 3), ("Hola, Mundo", 5)]:
    print(f"{texto!r} -> {cifrar(texto, n)!r}")

# Comprobaciones: descifrar es cifrar con -n
assert cifrar("xyz", 3) == "abc"
assert cifrar("Hola, Mundo", 5) == "Mtqf, Rzsit"
assert cifrar(cifrar("Hola, Mundo", 5), -5) == "Hola, Mundo"
print("Todas las comprobaciones correctas")
