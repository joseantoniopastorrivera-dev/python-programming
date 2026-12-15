# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que cuente las vocales de un texto sin importar mayúsculas ni tildes.

# Definimos una función que cuenta las vocales
def contar_vocales(texto):
    """Devuelve cuántas vocales tiene el texto."""
    return sum(1 for letra in texto.lower() if letra in "aeiouáéíóúü")  # sum de unos = contar


# Probamos con varios casos
for texto in ["Hola mundo", "xyz", "murciélago"]:
    print(f"{texto!r} -> {contar_vocales(texto)} vocales")

# Comprobaciones
assert contar_vocales("Hola mundo") == 4
assert contar_vocales("xyz") == 0
assert contar_vocales("AEIOU") == 5
assert contar_vocales("murciélago") == 5
print("Todas las comprobaciones correctas")
