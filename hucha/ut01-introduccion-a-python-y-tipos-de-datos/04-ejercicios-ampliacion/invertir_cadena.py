# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que dé la vuelta a una cadena de dos formas: con slicing ([::-1]) y con un bucle,
# y compruebe que las dos dan lo mismo.

# Definimos una función que invierte la cadena con un bucle
def invertir(texto):
    """Devuelve el texto al revés recorriéndolo letra a letra."""
    resultado = ""
    for letra in texto:
        resultado = letra + resultado  # Cada letra nueva va delante
    return resultado


# Probamos con varios casos
for texto in ["hola", "", "Python 3"]:
    print(f"{texto!r} -> {invertir(texto)!r} / slicing {texto[::-1]!r}")  # [::-1] recorre con paso -1

# Comprobaciones: assert detiene el programa con un error si la condición es falsa
assert invertir("hola") == "hola"[::-1] == "aloh"
assert invertir("") == ""
assert invertir("Python 3") == "3 nohtyP"
print("Todas las comprobaciones correctas")
