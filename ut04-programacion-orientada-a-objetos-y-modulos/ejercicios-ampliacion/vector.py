# Autor: JAPR
# Fecha: 03/12/2026
# Crea una clase Vector de cualquier número de dimensiones (guarda las componentes en una tupla) con:
#   +, - y == entre vectores (__add__, __sub__, __eq__), * por un número a ambos lados
#   (__mul__ y __rmul__), abs(v) para el módulo (__abs__), v[i] para leer una componente
#   (__getitem__), len(v) (__len__), recorrerlo con for (__iter__) y __repr__ como Vector(1, 2, 3).
# Sumar vectores de distinta dimensión lanza ValueError.

import math


class Vector:
    def __init__(self, *componentes):  # *componentes recoge todos los argumentos en una tupla
        self._c = tuple(componentes)

    def _misma_dimension(self, otro):
        if len(self) != len(otro):
            raise ValueError(f"Dimensiones distintas: {len(self)} y {len(otro)}")

    def __add__(self, otro):
        self._misma_dimension(otro)
        # zip empareja las componentes; el * del principio las pasa como argumentos sueltos
        return Vector(*(a + b for a, b in zip(self, otro)))

    def __sub__(self, otro):
        self._misma_dimension(otro)
        return Vector(*(a - b for a, b in zip(self, otro)))

    def __mul__(self, k):   # v * 3
        return Vector(*(a * k for a in self))

    def __rmul__(self, k):  # 3 * v: Python prueba primero int.__mul__ y, al fallar, llama a este
        return self * k

    def __abs__(self):
        return math.sqrt(sum(a * a for a in self))

    def __eq__(self, otro):
        return isinstance(otro, Vector) and self._c == otro._c

    def __getitem__(self, i):
        return self._c[i]

    def __len__(self):
        return len(self._c)

    def __iter__(self):
        return iter(self._c)

    def __repr__(self):
        return f"Vector{self._c}"


if __name__ == "__main__":
    v = Vector(1, 2, 2)
    w = Vector(3, 0, -1)
    print(f"v = {v}, w = {w}")
    print(f"v + w = {v + w}, v - w = {v - w}")
    print(f"2 * v = {2 * v}, v * 2 = {v * 2}")
    print(f"|v| = {abs(v)}, v[1] = {v[1]}, len(v) = {len(v)}, lista = {list(v)}")

    # Comprobaciones
    assert v + w == Vector(4, 2, 1)
    assert 2 * v == v * 2 == Vector(2, 4, 4)
    assert abs(v) == 3
    try:
        v + Vector(1, 2)
        assert False
    except ValueError as e:
        print(f"Error esperado: {e}")
    print("Todas las comprobaciones correctas")
