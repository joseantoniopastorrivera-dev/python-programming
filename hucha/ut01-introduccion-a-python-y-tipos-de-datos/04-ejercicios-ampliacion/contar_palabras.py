# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que cuente las palabras de un texto aunque tenga espacios de sobra.
# split() sin argumentos ya ignora los espacios repetidos y los de los extremos.

# Definimos una función que cuenta las palabras
def contar_palabras(texto):
    """Devuelve el número de palabras."""
    return len(texto.split())


# Probamos con varios casos
for texto in ["hola mundo", "  uno  dos tres ", ""]:
    print(f"{texto!r} -> {contar_palabras(texto)}")

# Comprobaciones
assert contar_palabras("hola mundo") == 2
assert contar_palabras("  uno  dos tres ") == 3
assert contar_palabras("") == 0
assert "a  b".split(" ") == ["a", "", "b"]  # Con split(" ") sí aparecen palabras vacías
print("Todas las comprobaciones correctas")
