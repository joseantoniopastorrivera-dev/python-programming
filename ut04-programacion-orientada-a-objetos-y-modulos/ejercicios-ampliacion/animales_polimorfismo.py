# Autor: JAPR
# Fecha: 03/12/2026
# Crea una clase abstracta Animal (con el módulo abc) que tenga nombre, un método abstracto sonido() y un
# método presentarse() que use sonido(). Crea Perro, Gato y Vaca, que redefinen sonido(), y Pato, que
# además puede volar gracias a una clase mixin Volador con el método volar().
# Recorre una lista de animales y llama a presentarse() en todos (polimorfismo); solo los que vuelan
# deben volar (usa isinstance). Comprueba que no se puede crear un Animal directamente.

# Importamos lo necesario para clases abstractas
from abc import ABC, abstractmethod


class Animal(ABC):  # Hereda de ABC: así puede tener métodos abstractos
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def sonido(self):
        """Cada animal lo tiene que escribir; si no, no se puede crear."""

    def presentarse(self):
        return f"Soy {self.nombre} el {type(self).__name__.lower()} y hago {self.sonido()}"


class Volador:  # Mixin: una clase pequeña que añade una capacidad
    def volar(self):
        return f"{self.nombre} sale volando"


class Perro(Animal):
    def sonido(self):
        return "guau"


class Gato(Animal):
    def sonido(self):
        return "miau"


class Vaca(Animal):
    def sonido(self):
        return "muuu"


class Pato(Animal, Volador):  # Herencia múltiple
    def sonido(self):
        return "cuac"


if __name__ == "__main__":
    granja = [Perro("Toby"), Gato("Misi"), Vaca("Lola"), Pato("Donaldo")]
    print("--LA GRANJA--")
    voladores = 0
    for animal in granja:
        print(" ", animal.presentarse())  # Cada uno usa su propio sonido()
        if isinstance(animal, Volador):
            print("   ", animal.volar())
            voladores += 1

    # Comprobaciones
    assert voladores == 1
    try:
        Animal("Nadie")
        assert False
    except TypeError as e:  # Python no deja instanciar una clase con métodos abstractos
        print(f"Error esperado: {e}")
    print("Todas las comprobaciones correctas")
