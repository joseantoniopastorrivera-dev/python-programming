# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que diga de qué tipo es un carácter: letra mayúscula, letra minúscula,
# dígito, espacio u otro símbolo. Usa los métodos isupper, islower, isdigit e isspace.

# Definimos una función que clasifica el carácter
def tipo(c):
    """Devuelve el tipo de carácter como texto."""
    if c.isupper():
        return "mayúscula"
    elif c.islower():
        return "minúscula"
    elif c.isdigit():
        return "dígito"
    elif c.isspace():
        return "espacio"
    return "símbolo"


# Probamos con varios casos
for c in ["A", "ñ", "7", " ", "?"]:
    print(f"{c!r} -> {tipo(c)}")

# Comprobaciones
assert [tipo(c) for c in "Añ7 ?"] == ["mayúscula", "minúscula", "dígito", "espacio", "símbolo"]
print("Todas las comprobaciones correctas")
