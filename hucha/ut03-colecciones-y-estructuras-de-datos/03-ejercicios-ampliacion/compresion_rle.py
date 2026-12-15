# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que comprima un texto con RLE ("aaabcc" pasa a "a3b1c2") usando itertools.groupby,
# que agrupa los caracteres iguales seguidos, y otro que lo descomprima.

# Importamos groupby
from itertools import groupby
import re


# Definimos la compresión
def comprimir(texto):
    """Devuelve el texto comprimido con RLE."""
    return "".join(f"{c}{len(list(grupo))}" for c, grupo in groupby(texto))


# Definimos la descompresión
def descomprimir(codigo):
    """Deshace la compresión RLE."""
    return "".join(c * int(n) for c, n in re.findall(r"(\D)(\d+)", codigo))  # Letra seguida de cifras


# Probamos con varios casos
for texto in ["aaabccdddd", "abc", "z" * 12, ""]:
    print(f"{texto!r} -> {comprimir(texto)!r}")

# Comprobaciones
assert comprimir("aaabccdddd") == "a3b1c2d4"
assert comprimir("z" * 12) == "z12"
for texto in ["aaabccdddd", "abc", "z" * 12, ""]:
    assert descomprimir(comprimir(texto)) == texto
print("Todas las comprobaciones correctas")
