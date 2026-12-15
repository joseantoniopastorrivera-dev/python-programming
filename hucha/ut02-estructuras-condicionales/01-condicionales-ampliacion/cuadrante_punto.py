# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que diga en qué cuadrante está un punto (x, y), o si está en un eje o en el origen.

# Definimos una función que localiza el punto
def cuadrante(x, y):
    """Devuelve el cuadrante (1 a 4) o el eje donde está el punto."""
    if x == 0 and y == 0:
        return "origen"
    if x == 0:
        return "eje Y"
    if y == 0:
        return "eje X"
    if x > 0:
        return 1 if y > 0 else 4  # Operador ternario: valor si se cumple, si no el otro
    return 2 if y > 0 else 3


# Probamos con varios casos
for punto in [(1, 2), (-1, 2), (-1, -2), (1, -2), (0, 5), (3, 0), (0, 0)]:
    print(f"{punto} -> {cuadrante(*punto)}")

# Comprobaciones
assert [cuadrante(1, 2), cuadrante(-1, 2), cuadrante(-1, -2), cuadrante(1, -2)] == [1, 2, 3, 4]
assert cuadrante(0, 5) == "eje Y" and cuadrante(3, 0) == "eje X" and cuadrante(0, 0) == "origen"
print("Todas las comprobaciones correctas")
