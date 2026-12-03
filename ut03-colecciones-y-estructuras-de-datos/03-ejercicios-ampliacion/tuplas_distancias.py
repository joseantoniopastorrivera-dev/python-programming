# Autor: JAPR
# Fecha: 03/12/2026
# Tenemos una lista de ciudades como tuplas (nombre, x, y) con coordenadas en km. Escribe un programa que:
#   - calcule la distancia entre cada par de ciudades sin repetir parejas;
#   - diga qué dos ciudades están más cerca y cuáles más lejos;
#   - calcule la longitud de una ruta que pasa por todas en el orden de la lista y vuelve al inicio;
#   - busque una ruta mejor con el "vecino más cercano" (ir siempre a la ciudad no visitada más próxima).
# Usa desempaquetado de tuplas y math.dist.

# Importamos las herramientas
import math
from itertools import combinations

# Declaramos las ciudades como tuplas inmutables
CIUDADES = [("Madrid", 0, 0), ("Alcalá", 30, 5), ("Toledo", -10, -70), ("Segovia", -40, 80),
            ("Guadalajara", 55, 15), ("Ávila", -100, 40)]


def distancia(c1, c2):
    _, x1, y1 = c1  # Desempaquetamos y descartamos el nombre con _
    _, x2, y2 = c2
    return math.dist((x1, y1), (x2, y2))


def longitud_ruta(ruta):
    # Sumamos cada tramo y el de vuelta al inicio (ruta[i - 1] con i = 0 es la última)
    return sum(distancia(ruta[i - 1], ruta[i]) for i in range(len(ruta)))


# Distancias de todas las parejas: combinations da cada pareja una sola vez
parejas = [(distancia(a, b), a[0], b[0]) for a, b in combinations(CIUDADES, 2)]
parejas.sort()  # Las tuplas se ordenan por su primer elemento: la distancia
print(f"Más cerca: {parejas[0][1]} - {parejas[0][2]} ({parejas[0][0]:.1f} km)")
print(f"Más lejos: {parejas[-1][1]} - {parejas[-1][2]} ({parejas[-1][0]:.1f} km)")

# Ruta en el orden de la lista
original = longitud_ruta(CIUDADES)
print(f"Ruta en orden: {original:.1f} km")

# Ruta del vecino más cercano empezando en Madrid
pendientes = CIUDADES[1:]
ruta = [CIUDADES[0]]
while pendientes:
    siguiente = min(pendientes, key=lambda c: distancia(ruta[-1], c))  # min con criterio
    ruta.append(siguiente)
    pendientes.remove(siguiente)
mejor = longitud_ruta(ruta)
print("Vecino más cercano:", " -> ".join(c[0] for c in ruta), f"-> Madrid ({mejor:.1f} km)")

# Comprobaciones
assert len(parejas) == 15  # 6 ciudades: 6 * 5 / 2 parejas
assert mejor <= original
print("Todas las comprobaciones correctas")
