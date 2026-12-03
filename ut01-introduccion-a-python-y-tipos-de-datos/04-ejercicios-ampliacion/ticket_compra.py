# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida el nombre, el precio unitario y las unidades de tres productos e imprima un
# ticket alineado en columnas con f-strings: producto a la izquierda (15 huecos), unidades centradas
# y total a la derecha. Al final, la base imponible, el IVA (21 %) y el total.
# Los precios que se introducen ya llevan el IVA incluido.

# Declaramos la constante del IVA
IVA = 0.21

# Pedimos los tres productos y los guardamos en una lista de tuplas
productos = []
for i in range(3):
    nombre = input(f"Producto {i + 1}: ")
    precio = float(input("  Precio unitario (€): "))
    unidades = int(input("  Unidades: "))
    productos.append((nombre, precio, unidades))

# Imprimimos el ticket: < alinea a la izquierda, ^ centra y > alinea a la derecha
print()
print(f"{'PRODUCTO':<15}{'UDS':^6}{'TOTAL':>10}")
print("-" * 31)
total = 0
for nombre, precio, unidades in productos:  # Desempaquetamos cada tupla en tres variables
    importe = precio * unidades
    total += importe
    print(f"{nombre:<15}{unidades:^6}{importe:>10.2f}")
print("-" * 31)

# Separamos la base y el IVA: total = base * 1.21
base = total / (1 + IVA)
print(f"{'Base imponible':<21}{base:>10.2f}")
print(f"{'IVA 21 %':<21}{total - base:>10.2f}")
print(f"{'TOTAL':<21}{total:>10.2f}")
