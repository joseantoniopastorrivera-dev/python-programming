# Autor: JAPR
# Fecha: 03/12/2026
# Crea una clase Pila (último en entrar, primero en salir) que guarde los elementos en una lista privada
# (atributo con guion bajo) y tenga apilar, desapilar, cima, esta_vacia y __len__. Desapilar una pila
# vacía lanza IndexError con un mensaje claro.
# Úsala para comprobar si los paréntesis, corchetes y llaves de una expresión están equilibrados.

class Pila:
    def __init__(self):
        self._datos = []  # El guion bajo indica "no lo toques desde fuera"

    def apilar(self, elemento):
        self._datos.append(elemento)  # El final de la lista hace de cima

    def desapilar(self):
        if self.esta_vacia():
            raise IndexError("No se puede desapilar: la pila está vacía")
        return self._datos.pop()

    def cima(self):
        return None if self.esta_vacia() else self._datos[-1]

    def esta_vacia(self):
        return len(self._datos) == 0

    def __len__(self):  # Permite hacer len(pila)
        return len(self._datos)


def equilibrada(expresion):
    """Devuelve True si cada símbolo de apertura se cierra en el orden correcto."""
    pareja = {")": "(", "]": "[", "}": "{"}
    pila = Pila()
    for c in expresion:
        if c in "([{":
            pila.apilar(c)
        elif c in ")]}":
            # Si la pila está vacía o la cima no es su pareja, está mal
            if pila.esta_vacia() or pila.desapilar() != pareja[c]:
                return False
    return pila.esta_vacia()  # Si quedan aperturas sin cerrar, también está mal


if __name__ == "__main__":
    # Probamos la pila
    p = Pila()
    for x in (1, 2, 3):
        p.apilar(x)
    print(f"Tamaño {len(p)}, cima {p.cima()}, desapilo {p.desapilar()}, nueva cima {p.cima()}")

    # Probamos las expresiones
    pruebas = {"(a + b) * [c - {d / e}]": True, "(a + b]": False, "((a)": False, "a)(": False, "": True}
    for expr, esperado in pruebas.items():
        r = equilibrada(expr)
        print(f"{expr!r:28} -> {'equilibrada' if r else 'NO equilibrada'}")  # !r muestra las comillas
        assert r == esperado

    # Probamos el error
    try:
        Pila().desapilar()
    except IndexError as e:
        print(f"Error esperado: {e}")
    print("Todas las comprobaciones correctas")
