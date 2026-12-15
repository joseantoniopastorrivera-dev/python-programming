# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que agrupe las palabras que son anagramas entre sí (tienen las mismas letras).
# Truco: dos anagramas, con las letras ordenadas, dan la misma cadena, que sirve de clave.

# Definimos una función que agrupa los anagramas
def agrupar_anagramas(palabras):
    """Devuelve una lista de grupos de anagramas."""
    grupos = {}
    for p in palabras:
        clave = "".join(sorted(p.lower()))  # sorted devuelve una lista de letras; join la une
        grupos.setdefault(clave, []).append(p)
    return list(grupos.values())


# Probamos con un caso
palabras = ["amor", "roma", "mora", "perro", "ramo", "error"]
grupos = agrupar_anagramas(palabras)
print(grupos)

# Comprobaciones
assert grupos == [["amor", "roma", "mora", "ramo"], ["perro"], ["error"]]
print("Todas las comprobaciones correctas")
