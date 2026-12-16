# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que invierta un diccionario de alumnos y grupos para obtener, por cada grupo,
# la lista de sus alumnos. Como varios alumnos comparten grupo, cada valor pasa a ser una lista.

# Definimos una función que invierte el diccionario
def invertir(diccionario):
    """Devuelve un diccionario valor -> lista de claves."""
    resultado = {}
    for clave, valor in diccionario.items():  # items da las parejas clave, valor
        resultado.setdefault(valor, []).append(clave)  # setdefault crea la lista si no existe
    return resultado


# Probamos con un caso
grupos = {"Ana": "1A", "Luis": "1B", "Eva": "1A", "Hugo": "1C", "Zoe": "1B"}
por_grupo = invertir(grupos)
print(por_grupo)

# Comprobaciones
assert por_grupo == {"1A": ["Ana", "Eva"], "1B": ["Luis", "Zoe"], "1C": ["Hugo"]}
assert invertir({}) == {}
print("Todas las comprobaciones correctas")
