# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida los tres lados de un triángulo y diga:
#   - si se puede formar (cada lado menor que la suma de los otros dos);
#   - si es equilátero, isósceles o escaleno;
#   - si es rectángulo, acutángulo u obtusángulo (compara el cuadrado del lado mayor con la suma de
#     los cuadrados de los otros dos).

# Pedimos los lados y los ordenamos: así c es siempre el mayor
lados = sorted([float(input("Lado 1: ")), float(input("Lado 2: ")), float(input("Lado 3: "))])
a, b, c = lados

# Comprobamos si existe el triángulo (con el mayor ordenado, basta una comprobación)
if c >= a + b:
    print("Con esos lados no se puede formar un triángulo")
else:
    # Clasificamos por lados
    if a == b == c:  # Python permite encadenar comparaciones
        por_lados = "equilátero"
    elif a == b or b == c:
        por_lados = "isósceles"
    else:
        por_lados = "escaleno"

    # Clasificamos por ángulos; usamos una tolerancia porque los decimales no son exactos
    diferencia = c ** 2 - (a ** 2 + b ** 2)
    if abs(diferencia) < 1e-9:
        por_angulos = "rectángulo"
    elif diferencia < 0:
        por_angulos = "acutángulo"
    else:
        por_angulos = "obtusángulo"

    print(f"Es un triángulo {por_lados} y {por_angulos}")
