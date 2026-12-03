# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida un número n y muestre:
#   - los n primeros términos de Fibonacci (0, 1, 1, 2, 3, 5...);
#   - el primer término que tiene más de 100 cifras y su posición;
#   - el cociente entre dos términos seguidos, que se acerca al número áureo (1,6180339...).
# Python trabaja con enteros de cualquier tamaño, así que no hay desbordamiento.

# Pedimos cuántos términos queremos
n = int(input("¿Cuántos términos? "))

# Generamos los términos con asignación múltiple: a pasa a valer b, y b la suma
a, b = 0, 1
terminos = []
for _ in range(n):  # _ indica que no usamos la variable del bucle
    terminos.append(a)
    a, b = b, a + b
print(", ".join(str(t) for t in terminos))

# Buscamos el primero con más de 100 cifras
a, b, posicion = 0, 1, 1
while len(str(a)) <= 100:
    a, b = b, a + b
    posicion += 1
print(f"El término {posicion} es el primero con más de 100 cifras ({len(str(a))} cifras)")

# Mostramos la aproximación al número áureo
aureo = (1 + 5 ** 0.5) / 2
print(f"b/a = {b / a:.12f}  número áureo = {aureo:.12f}")
