# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que diga si un carácter es una vocal, en mayúscula o minúscula y con tilde o sin ella.

# Definimos una función que comprueba la vocal
def es_vocal(c):
    """Devuelve True si c es una sola vocal."""
    return len(c) == 1 and c.lower() in "aeiouáéíóúü"  # in busca dentro de la cadena


# Probamos con varios casos
for c in ["a", "E", "ó", "b", "ae"]:
    print(f"{c!r} -> {es_vocal(c)}")

# Comprobaciones
assert es_vocal("a") and es_vocal("E") and es_vocal("ó")
assert not es_vocal("b")
assert not es_vocal("ae")  # Sin la comprobación de longitud, "ae" in "aeiou" daría True
print("Todas las comprobaciones correctas")
