# Autor: JAPR
# Fecha: 03/12/2026
# Crea una clase Fraccion que se simplifique sola al crearse (con math.gcd), lleve el signo en el
# numerador y no admita denominador 0 (ZeroDivisionError). Sobrecarga los operadores +, -, *, / y ==
# con los métodos especiales __add__, __sub__, __mul__, __truediv__ y __eq__, y __str__ para mostrarla
# como "3/4". Añade __float__ para convertirla a decimal.

# Importamos gcd (máximo común divisor)
from math import gcd


class Fraccion:
    def __init__(self, numerador, denominador=1):
        if denominador == 0:
            raise ZeroDivisionError("El denominador no puede ser 0")
        # Pasamos el signo al numerador
        if denominador < 0:
            numerador, denominador = -numerador, -denominador
        # Simplificamos dividiendo entre el MCD
        d = gcd(numerador, denominador)
        self.num = numerador // d
        self.den = denominador // d

    # Métodos especiales: Python los llama solos al usar los operadores
    def __add__(self, otra):   # self + otra
        return Fraccion(self.num * otra.den + otra.num * self.den, self.den * otra.den)

    def __sub__(self, otra):   # self - otra
        return Fraccion(self.num * otra.den - otra.num * self.den, self.den * otra.den)

    def __mul__(self, otra):   # self * otra
        return Fraccion(self.num * otra.num, self.den * otra.den)

    def __truediv__(self, otra):  # self / otra: multiplicamos por la inversa
        return Fraccion(self.num * otra.den, self.den * otra.num)

    def __eq__(self, otra):    # self == otra (están simplificadas, basta comparar los dos números)
        if isinstance(otra, int):
            otra = Fraccion(otra)  # Así Fraccion(4, 2) == 2 es True
        elif not isinstance(otra, Fraccion):
            return NotImplemented  # Python prueba entonces otra == self y, si no, da False
        return self.num == otra.num and self.den == otra.den

    def __float__(self):       # float(self)
        return self.num / self.den

    def __str__(self):         # str(self) y print(self)
        return str(self.num) if self.den == 1 else f"{self.num}/{self.den}"


# Programa principal: solo se ejecuta si lanzamos este fichero, no si lo importamos
if __name__ == "__main__":
    a = Fraccion(6, 8)
    b = Fraccion(1, -3)
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a * b = {a * b}")
    print(f"a / b = {a / b}")
    print(f"float(a) = {float(a)}")

    # Comprobaciones
    assert str(a) == "3/4" and str(b) == "-1/3"
    assert a + b == Fraccion(5, 12)
    assert Fraccion(4, 2) == 2 and Fraccion(1, 2) != "1/2"
    assert Fraccion(1, 2) + Fraccion(1, 2) == Fraccion(1)
    try:
        Fraccion(1, 0)
        assert False, "Debería haber fallado"
    except ZeroDivisionError as e:
        print(f"Error esperado: {e}")
    print("Todas las comprobaciones correctas")
