# Autor: JAPR
# Fecha: 03/12/2026
# Crea una clase Producto (código, nombre, precio, stock) y una clase Inventario que guarde los productos
# en un diccionario por código (composición: el inventario TIENE productos). El inventario permite:
# añadir (sin códigos repetidos), vender (resta stock; si no hay bastante lanza una excepción propia
# StockInsuficiente), reponer, valor_total(), bajo_stock(minimo) y __contains__ para usar "in".
# Lleva la cuenta de los ingresos por ventas.

class StockInsuficiente(Exception):
    """Excepción propia: hereda de Exception."""


class Producto:
    def __init__(self, codigo, nombre, precio, stock=0):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __repr__(self):  # __repr__ se usa al mostrar el objeto dentro de una lista
        return f"{self.nombre}({self.stock})"


class Inventario:
    def __init__(self):
        self._productos = {}
        self.ingresos = 0.0

    def anadir(self, producto):
        if producto.codigo in self._productos:
            raise KeyError(f"El código {producto.codigo} ya existe")
        self._productos[producto.codigo] = producto

    def vender(self, codigo, cantidad):
        p = self._productos[codigo]  # Si el código no existe, Python lanza KeyError
        if cantidad <= 0:  # Con -5 subiría el stock y bajarían los ingresos
            raise ValueError(f"La cantidad debe ser positiva: {cantidad}")
        if cantidad > p.stock:
            raise StockInsuficiente(f"Solo quedan {p.stock} de {p.nombre}")
        p.stock -= cantidad
        self.ingresos += cantidad * p.precio
        return cantidad * p.precio

    def reponer(self, codigo, cantidad):
        if cantidad <= 0:  # Reponer en negativo sería vender sin cobrar
            raise ValueError(f"La cantidad debe ser positiva: {cantidad}")
        self._productos[codigo].stock += cantidad

    def valor_total(self):
        return sum(p.precio * p.stock for p in self._productos.values())

    def bajo_stock(self, minimo):
        return [p for p in self._productos.values() if p.stock < minimo]

    def __contains__(self, codigo):  # Permite escribir: "A1" in inventario
        return codigo in self._productos


if __name__ == "__main__":
    inv = Inventario()
    inv.anadir(Producto("T1", "Teclado", 25.0, 10))
    inv.anadir(Producto("R1", "Ratón", 12.5, 3))
    inv.anadir(Producto("M1", "Monitor", 150.0, 2))
    print(f"Valor del almacén: {inv.valor_total():.2f} €")

    # Vendemos, con un error de stock por medio
    print(f"Vendo 4 teclados: {inv.vender('T1', 4):.2f} €")
    try:
        inv.vender("M1", 5)
    except StockInsuficiente as e:
        print(f"Error esperado: {e}")
    inv.reponer("R1", 10)
    try:
        inv.vender("T1", -5)
    except ValueError as e:
        print(f"Error esperado: {e}")

    print(f"Ingresos: {inv.ingresos:.2f} €, bajo stock (<5): {inv.bajo_stock(5)}")
    print(f"¿Está T1? {'T1' in inv}  ¿Está X9? {'X9' in inv}")

    # Comprobaciones
    assert inv.ingresos == 100.0
    assert [p.codigo for p in inv.bajo_stock(5)] == ["M1"]
    assert inv.valor_total() == 6 * 25 + 13 * 12.5 + 2 * 150
    print("Todas las comprobaciones correctas")
