# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida el precio de un producto y el dinero entregado (en euros, con decimales)
# y calcule la vuelta con el menor número de billetes y monedas posibles.
# Trabaja en céntimos enteros para evitar los errores de redondeo de los decimales.

# Pedimos los importes
precio = float(input("Precio (€): "))
entregado = float(input("Entregado (€): "))

# Pasamos a céntimos con round para que 0.1 + 0.2 no dé 30.000000000000004 céntimos
vuelta = round((entregado - precio) * 100)

# Tupla con los valores disponibles en céntimos, de mayor a menor
valores = (5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1)

# Comprobamos que el dinero llega
if vuelta < 0:
    print(f"Faltan {-vuelta / 100:.2f} €")
else:
    print(f"Vuelta: {vuelta / 100:.2f} €")
    # Recorremos los valores y vemos cuántas piezas de cada uno caben
    for valor in valores:
        cantidad = vuelta // valor
        if cantidad > 0:
            tipo = "billete" if valor >= 500 else "moneda"  # Expresión condicional en una línea
            print(f"  {cantidad} x {tipo} de {valor / 100:.2f} €")
            vuelta = vuelta % valor
