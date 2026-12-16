# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que, a partir de una lista de ventas (producto, unidades, precio), calcule el total
# facturado por producto y muestre los tres que más facturan, de mayor a menor.

# Declaramos los datos
ventas = [("teclado", 3, 25.0), ("ratón", 10, 12.5), ("monitor", 2, 180.0),
          ("teclado", 2, 25.0), ("cable", 30, 3.0), ("ratón", 4, 12.5)]

# Acumulamos lo facturado por producto
total = {}
for producto, unidades, precio in ventas:  # Desempaquetamos cada tupla en tres variables
    total[producto] = total.get(producto, 0) + unidades * precio

# Ordenamos por el total, de mayor a menor, y nos quedamos con tres
top = sorted(total.items(), key=lambda par: par[1], reverse=True)[:3]
for posicion, (producto, euros) in enumerate(top, start=1):
    print(f"{posicion}. {producto}: {euros:.2f} €")

# Comprobaciones
assert total == {"teclado": 125.0, "ratón": 175.0, "monitor": 360.0, "cable": 90.0}
assert top == [("monitor", 360.0), ("ratón", 175.0), ("teclado", 125.0)]
print("Todas las comprobaciones correctas")
