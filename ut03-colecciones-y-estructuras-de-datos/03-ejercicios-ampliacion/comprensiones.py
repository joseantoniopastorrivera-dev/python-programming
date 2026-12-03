# Autor: JAPR
# Fecha: 03/12/2026
# Resuelve cada apartado primero con un bucle y después con una comprensión (de lista, de diccionario o
# de conjunto), y comprueba que dan lo mismo:
#   a) los cuadrados de los pares del 1 al 20;
#   b) un diccionario {palabra: longitud} de las palabras de más de 4 letras;
#   c) el conjunto de iniciales de una lista de nombres;
#   d) aplanar una lista de listas;
#   e) la tabla de notas con "APTO"/"NO APTO" usando una expresión condicional.

# a) Cuadrados de los pares
cuadrados = []
for n in range(1, 21):
    if n % 2 == 0:
        cuadrados.append(n ** 2)
assert cuadrados == [n ** 2 for n in range(1, 21) if n % 2 == 0]
print("a)", cuadrados)

# b) Diccionario de longitudes
palabras = "la programación en python resulta bastante agradable".split()
longitudes = {}
for p in palabras:
    if len(p) > 4:
        longitudes[p] = len(p)
assert longitudes == {p: len(p) for p in palabras if len(p) > 4}
print("b)", longitudes)

# c) Conjunto de iniciales (un set no guarda repetidos)
nombres = ["Ana", "Alberto", "Luis", "Lucía", "Eva"]
iniciales = set()
for n in nombres:
    iniciales.add(n[0])
assert iniciales == {n[0] for n in nombres}
print("c)", sorted(iniciales))

# d) Aplanar: en la comprensión los for van en el mismo orden que en los bucles anidados
anidada = [[1, 2], [3], [4, 5, 6]]
plana = []
for sub in anidada:
    for x in sub:
        plana.append(x)
assert plana == [x for sub in anidada for x in sub]
print("d)", plana)

# e) Notas con expresión condicional (valor_si_verdad if condición else valor_si_falso)
notas = {"Ana": 7.5, "Luis": 4.2, "Eva": 5.0}
resultado = {}
for alumno, nota in notas.items():
    resultado[alumno] = "APTO" if nota >= 5 else "NO APTO"
assert resultado == {a: ("APTO" if n >= 5 else "NO APTO") for a, n in notas.items()}
print("e)", resultado)

print("Todas las comprobaciones correctas")
