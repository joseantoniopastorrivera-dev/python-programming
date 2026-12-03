# Autor: JAPR
# Fecha: 03/12/2026
# Crea una clase Rectangulo con base y altura protegidas por propiedades (@property) que no admitan
# valores menores o iguales que 0 (ValueError). Tiene area(), perimetro() y __str__.
# Crea una clase Cuadrado que herede de Rectangulo y use super().__init__ con el mismo lado dos veces.
# Añade un método de clase Rectangulo.desde_texto("3x4") y compara dos figuras por área con __lt__.

class Rectangulo:
    def __init__(self, base, altura):
        # Al asignar pasamos por los setters, que validan
        self.base = base
        self.altura = altura

    # Propiedad: se usa como un atributo (r.base) pero ejecuta este método
    @property
    def base(self):
        return self._base

    @base.setter
    def base(self, valor):
        if valor <= 0:
            raise ValueError("La base debe ser positiva")
        self._base = valor

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, valor):
        if valor <= 0:
            raise ValueError("La altura debe ser positiva")
        self._altura = valor

    # Método de clase: recibe la clase (cls) en vez del objeto; sirve para crear objetos de otra forma
    @classmethod
    def desde_texto(cls, texto):
        b, a = texto.lower().split("x")
        return cls(float(b), float(a))

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

    def __lt__(self, otro):  # Permite usar < y, con ello, sorted()
        return self.area() < otro.area()

    def __str__(self):
        # type(self).__name__ da el nombre de la clase real (Rectangulo o Cuadrado)
        return f"{type(self).__name__} {self.base:g}x{self.altura:g} (área {self.area():g})"


class Cuadrado(Rectangulo):
    def __init__(self, lado):
        super().__init__(lado, lado)  # Llamamos al constructor del padre


if __name__ == "__main__":
    figuras = [Rectangulo(3, 4), Cuadrado(3), Rectangulo.desde_texto("2x10"), Cuadrado(1.5)]
    print("--ORDENADAS POR ÁREA--")
    for f in sorted(figuras):  # sorted usa __lt__ para comparar
        print(f"  {f}, perímetro {f.perimetro():g}")

    # Comprobaciones
    assert sorted(figuras)[0].area() == 2.25
    assert isinstance(Cuadrado(2), Rectangulo)  # Un cuadrado también es un rectángulo
    try:
        figuras[0].altura = -1
        assert False
    except ValueError as e:
        print(f"Error esperado: {e}")
    print("Todas las comprobaciones correctas")
