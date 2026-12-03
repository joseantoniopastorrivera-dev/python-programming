# Autor: JAPR
# Fecha: 03/12/2026
# Simula la cola de una impresora compartida. Crea una clase Trabajo (usuario, documento, páginas,
# prioritario) con @dataclass y una clase Impresora que use collections.deque:
#   - enviar(trabajo): los prioritarios se ponen delante (appendleft) y el resto al final;
#   - imprimir_siguiente(): saca el primero, suma sus páginas y lo devuelve;
#   - cancelar(usuario): quita todos los trabajos de ese usuario;
#   - un atributo de clase que cuente cuántas impresoras se han creado.
# Si el papel (atributo de cada impresora) no llega para un trabajo, se queda en la cola y se avisa.

from collections import deque
from dataclasses import dataclass


@dataclass  # Crea solo __init__, __repr__ y __eq__ a partir de los atributos
class Trabajo:
    usuario: str
    documento: str
    paginas: int
    prioritario: bool = False


class Impresora:
    creadas = 0  # Atributo de clase: compartido por todas las impresoras

    def __init__(self, nombre, papel):
        self.nombre = nombre
        self.papel = papel
        self.cola = deque()  # deque añade y quita por los dos lados de forma eficiente
        self.impresas = 0
        Impresora.creadas += 1

    def enviar(self, trabajo):
        if trabajo.prioritario:
            self.cola.appendleft(trabajo)
        else:
            self.cola.append(trabajo)

    def imprimir_siguiente(self):
        if not self.cola:
            return None
        trabajo = self.cola[0]  # Miramos el primero sin sacarlo todavía
        if trabajo.paginas > self.papel:
            print(f"  [{self.nombre}] Sin papel para '{trabajo.documento}' ({trabajo.paginas} págs., quedan {self.papel})")
            return None
        self.cola.popleft()
        self.papel -= trabajo.paginas
        self.impresas += trabajo.paginas
        print(f"  [{self.nombre}] Imprimiendo '{trabajo.documento}' de {trabajo.usuario}")
        return trabajo

    def cancelar(self, usuario):
        antes = len(self.cola)
        self.cola = deque(t for t in self.cola if t.usuario != usuario)
        return antes - len(self.cola)


if __name__ == "__main__":
    sala = Impresora("Sala DAM", papel=40)
    Impresora("Secretaría", papel=500)
    sala.enviar(Trabajo("ana", "apuntes.pdf", 12))
    sala.enviar(Trabajo("luis", "examen.pdf", 5, prioritario=True))
    sala.enviar(Trabajo("eva", "proyecto.pdf", 30))
    sala.enviar(Trabajo("hugo", "memes.pdf", 3))
    sala.enviar(Trabajo("hugo", "mas-memes.pdf", 4))
    print("Cola:", [t.documento for t in sala.cola])

    print(f"Cancelados de hugo: {sala.cancelar('hugo')}")
    print("--IMPRIMIMOS--")
    while sala.imprimir_siguiente():
        pass

    print(f"Páginas impresas: {sala.impresas}, papel restante: {sala.papel}, pendientes: {len(sala.cola)}")
    print(f"Impresoras creadas: {Impresora.creadas}")

    # Comprobaciones: el examen va primero, el proyecto se queda por falta de papel
    assert sala.impresas == 17 and len(sala.cola) == 1 and sala.cola[0].documento == "proyecto.pdf"
    assert Impresora.creadas == 2
    print("Todas las comprobaciones correctas")
