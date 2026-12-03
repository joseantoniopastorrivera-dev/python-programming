# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que quite los elementos repetidos de una lista conservando el orden de la primera
# aparición, de tres formas: con un bucle y una lista auxiliar, con un conjunto de "vistos" y con
# dict.fromkeys. Explica por qué set(lista) no sirve si importa el orden.
# Muestra también qué elementos estaban repetidos y cuántas veces.

# Declaramos la lista de prueba
alumnos = ["Ana", "Luis", "Ana", "Eva", "Hugo", "Luis", "Ana", "Zoe"]

# Forma 1: bucle con lista auxiliar (comprobar "in" en una lista es lento si es muy larga)
sin_rep1 = []
for a in alumnos:
    if a not in sin_rep1:
        sin_rep1.append(a)

# Forma 2: conjunto de vistos (comprobar "in" en un set es casi instantáneo)
vistos = set()
sin_rep2 = []
for a in alumnos:
    if a not in vistos:
        vistos.add(a)
        sin_rep2.append(a)

# Forma 3: las claves de un diccionario no se repiten y conservan el orden de inserción
sin_rep3 = list(dict.fromkeys(alumnos))

# Mostramos los resultados
print("Original:      ", alumnos)
print("Sin repetidos: ", sin_rep1)
print("Con set():     ", set(alumnos), "<- un conjunto no garantiza el orden")

# Buscamos los repetidos con su número de apariciones
repetidos = {a: alumnos.count(a) for a in sin_rep1 if alumnos.count(a) > 1}
print("Repetidos:     ", repetidos)

# Comprobaciones: assert detiene el programa con un error si la condición es falsa
assert sin_rep1 == sin_rep2 == sin_rep3 == ["Ana", "Luis", "Eva", "Hugo", "Zoe"]
assert repetidos == {"Ana": 3, "Luis": 2}
print("Todas las comprobaciones correctas")
