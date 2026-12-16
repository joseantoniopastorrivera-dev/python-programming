# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que genere los 20 primeros números triangulares (1, 3, 6, 10...) sumando
# 1 + 2 + ... + n con un bucle, y compruebe que coinciden con la fórmula n(n + 1) / 2.

# Generamos los números con un bucle acumulando la suma
triangulares = []
suma = 0
for n in range(1, 21):
    suma += n
    triangulares.append(suma)
print(f"Triangulares: {triangulares}")

# Comprobaciones
assert triangulares[:5] == [1, 3, 6, 10, 15]
for n, t in enumerate(triangulares, start=1):  # enumerate da la posición y el valor
    assert t == n * (n + 1) // 2
print("Todas las comprobaciones correctas")
