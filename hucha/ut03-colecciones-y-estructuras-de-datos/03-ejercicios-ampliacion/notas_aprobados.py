# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que, a partir de un diccionario alumno -> nota, saque los aprobados con una
# comprensión de diccionario, la nota media y el alumno con mejor nota.

# Declaramos los datos
notas = {"Ana": 7.5, "Luis": 4.0, "Eva": 9.2, "Hugo": 5.0, "Zoe": 3.8}

# Calculamos lo que pide el enunciado
aprobados = {nombre: nota for nombre, nota in notas.items() if nota >= 5}
media = sum(notas.values()) / len(notas)
mejor = max(notas, key=notas.get)  # Compara por el valor, no por el nombre

# Mostramos los resultados
print(f"Aprobados: {aprobados}")
print(f"Media: {media:.2f}, mejor nota: {mejor}")

# Comprobaciones
assert aprobados == {"Ana": 7.5, "Eva": 9.2, "Hugo": 5.0}
assert round(media, 2) == 5.9
assert mejor == "Eva"
print("Todas las comprobaciones correctas")
