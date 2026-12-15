# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que cuente cuántas palabras de cada longitud tiene un texto y dibuje un histograma
# con asteriscos, una fila por longitud. En Python, "*" * 3 da "***".

# Importamos Counter
from collections import Counter


# Definimos una función que construye las filas
def histograma(texto):
    """Devuelve una lista de filas "longitud | asteriscos"."""
    cuenta = Counter(len(p) for p in texto.split())
    return [f"{longitud:2} | {'*' * veces}" for longitud, veces in sorted(cuenta.items())]


# Probamos con un texto
texto = "en un lugar de la mancha de cuyo nombre no quiero acordarme"
filas = histograma(texto)
print("\n".join(filas))

# Comprobaciones
assert filas[0] == " 2 | ******"
assert filas == [" 2 | ******", " 4 | *", " 5 | *", " 6 | ***", " 9 | *"]
print("Todas las comprobaciones correctas")
