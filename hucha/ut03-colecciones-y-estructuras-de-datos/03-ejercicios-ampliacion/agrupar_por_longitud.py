# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que agrupe las palabras de una frase según su longitud en un diccionario
# ordenado de menor a mayor longitud.

# Definimos una función que agrupa las palabras
def agrupar(frase):
    """Devuelve un diccionario longitud -> lista de palabras."""
    grupos = {}
    for palabra in frase.split():
        grupos.setdefault(len(palabra), []).append(palabra)
    return dict(sorted(grupos.items()))  # Ordenamos por la clave, la longitud


# Probamos con una frase
frase = "el sol sale por el este cada día"
grupos = agrupar(frase)
for longitud, palabras in grupos.items():
    print(f"{longitud} letras: {palabras}")

# Comprobaciones
assert grupos == {2: ["el", "el"], 3: ["sol", "por", "día"], 4: ["sale", "este", "cada"]}
assert list(grupos) == [2, 3, 4]
print("Todas las comprobaciones correctas")
