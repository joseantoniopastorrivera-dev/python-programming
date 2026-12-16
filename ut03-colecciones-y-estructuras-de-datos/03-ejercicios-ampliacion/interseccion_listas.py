# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que encuentre los elementos comunes de dos listas, sin repetidos y en el orden
# de la primera. Compáralo con la intersección de conjuntos (&), que pierde el orden.

# Definimos una función que busca los comunes
def comunes(a, b):
    """Devuelve los elementos de a que están en b, sin repetir y en orden."""
    en_b = set(b)  # Buscar en un set es mucho más rápido que en una lista
    resultado = []
    for x in a:
        if x in en_b and x not in resultado:
            resultado.append(x)
    return resultado


# Probamos con un caso
a = ["Python", "Java", "C", "Java", "SQL"]
b = ["SQL", "Java", "Kotlin"]
print(f"Comunes: {comunes(a, b)} / con conjuntos: {set(a) & set(b)}")

# Comprobaciones
assert comunes(a, b) == ["Java", "SQL"]
assert set(comunes(a, b)) == set(a) & set(b)
assert comunes([1, 2], []) == []
print("Todas las comprobaciones correctas")
