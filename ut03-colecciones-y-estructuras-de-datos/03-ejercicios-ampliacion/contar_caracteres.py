# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que cuente cuántas veces aparece cada letra de un texto con un diccionario
# y compruebe el resultado con collections.Counter. Di cuál es la más repetida.

# Importamos Counter
from collections import Counter


# Definimos una función con un diccionario
def contar(texto):
    """Devuelve un diccionario letra -> apariciones (sin espacios)."""
    cuenta = {}
    for c in texto.replace(" ", ""):
        cuenta[c] = cuenta.get(c, 0) + 1  # get devuelve 0 si la letra aún no está
    return cuenta


# Probamos con un texto
texto = "programar en python"
cuenta = contar(texto)
mas = max(cuenta, key=cuenta.get)
print(f"{cuenta}\nMás repetida: {mas!r} ({cuenta[mas]} veces)")

# Comprobaciones
assert cuenta == Counter(texto.replace(" ", ""))
assert cuenta["r"] == 3 and cuenta["o"] == 2 and mas == "r"
print("Todas las comprobaciones correctas")
