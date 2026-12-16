# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que encuentre la palabra más larga de una frase con max y key=len,
# quitando antes los signos de puntuación. Si hay empate, max devuelve la primera.

# Importamos string para tener la lista de signos de puntuación
import string


# Definimos una función que busca la palabra
def mas_larga(frase):
    """Devuelve la palabra más larga, sin signos de puntuación."""
    limpia = frase.translate(str.maketrans("", "", string.punctuation))  # Borra los signos
    return max(limpia.split(), key=len, default="")  # default evita el error con frases vacías


# Probamos con varios casos
for frase in ["Hola, mundo maravilloso.", "uno dos tres", ""]:
    print(f"{frase!r} -> {mas_larga(frase)!r}")

# Comprobaciones
assert mas_larga("Hola, mundo maravilloso.") == "maravilloso"
assert mas_larga("uno dos tres") == "tres"
assert mas_larga("ab cd") == "ab"
assert mas_larga("") == ""
print("Todas las comprobaciones correctas")
