# Autor: JAPR
# Fecha: 03/12/2026
# Trabaja con matrices como listas de listas. Escribe funciones para: mostrar una matriz alineada,
# trasponerla (filas por columnas), multiplicar dos matrices y comprobar si una matriz es simétrica.
# Haz la traspuesta de dos formas: con bucles anidados y con zip(*matriz).
# Ojo: crear una matriz con [[0] * 3] * 3 repite la MISMA fila tres veces; demuéstralo.

def mostrar(m):
    """Imprime la matriz con los números alineados."""
    for fila in m:
        print("  " + " ".join(f"{x:>4}" for x in fila))


def traspuesta(m):
    """Devuelve la traspuesta con bucles: la fila i pasa a ser la columna i."""
    filas, columnas = len(m), len(m[0])
    t = [[0] * filas for _ in range(columnas)]  # Comprensión: una fila NUEVA en cada vuelta
    for i in range(filas):
        for j in range(columnas):
            t[j][i] = m[i][j]
    return t


def multiplicar(a, b):
    """Multiplica a (n x m) por b (m x p): cada celda es fila de a por columna de b."""
    if len(a[0]) != len(b):
        raise ValueError("Las columnas de A deben coincidir con las filas de B")
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def es_simetrica(m):
    return m == traspuesta(m)


# Probamos con una matriz de 2 x 3
a = [[1, 2, 3],
     [4, 5, 6]]
print("A:")
mostrar(a)
print("Traspuesta de A:")
mostrar(traspuesta(a))
# zip(*a) reparte las filas como argumentos y junta los elementos de cada posición
assert traspuesta(a) == [list(col) for col in zip(*a)]

# Multiplicamos A por su traspuesta: el resultado siempre es simétrico
p = multiplicar(a, traspuesta(a))
print("A x Aᵗ:")
mostrar(p)
print("¿Es simétrica?", es_simetrica(p))
assert p == [[14, 32], [32, 77]] and es_simetrica(p)

# Demostramos la trampa de [[0] * 3] * 3
trampa = [[0] * 3] * 3
trampa[0][0] = 9
print("Con [[0]*3]*3, cambiar trampa[0][0] cambia las tres filas:", trampa)
assert trampa[2][0] == 9
print("Todas las comprobaciones correctas")
