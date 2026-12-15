# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que diga la categoría de una persona según su edad: bebé (0-2), niño (3-12),
# adolescente (13-17), adulto (18-64) o senior (65 o más). Las edades negativas no son válidas.

# Definimos una función que devuelve la categoría
def categoria(edad):
    """Devuelve la categoría de la edad."""
    if edad < 0:
        return "no válida"
    elif edad <= 2:
        return "bebé"
    elif 3 <= edad <= 12:  # Python permite encadenar comparaciones como en matemáticas
        return "niño"
    elif edad <= 17:
        return "adolescente"
    elif edad <= 64:
        return "adulto"
    return "senior"


# Probamos con varios casos
for edad in [-1, 0, 7, 15, 40, 80]:
    print(f"{edad} -> {categoria(edad)}")

# Comprobaciones
assert [categoria(e) for e in [-1, 2, 3, 12, 13, 17, 18, 64, 65]] == [
    "no válida", "bebé", "niño", "niño", "adolescente", "adolescente", "adulto", "adulto", "senior"]
print("Todas las comprobaciones correctas")
