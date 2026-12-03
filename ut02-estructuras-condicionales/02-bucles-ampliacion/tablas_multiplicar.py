# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida dos números (desde y hasta, del 1 al 10) y muestre las tablas de multiplicar
# de ese rango en columnas, una al lado de otra, con bucles anidados.
# Ejemplo con 2 y 4: tres columnas (tabla del 2, del 3 y del 4) de diez filas cada una.

# Pedimos el rango y lo validamos con un bucle hasta que sea correcto
while True:
    desde = int(input("Desde (1-10): "))
    hasta = int(input("Hasta (1-10): "))
    if 1 <= desde <= hasta <= 10:
        break  # El rango es válido: salimos del bucle infinito
    print("Rango incorrecto, prueba otra vez")

# Recorremos las filas (1 a 10) y, dentro, cada tabla del rango
for fila in range(1, 11):
    linea = ""
    for tabla in range(desde, hasta + 1):  # range no incluye el final, por eso sumamos 1
        linea += f"{tabla:>2} x {fila:>2} = {tabla * fila:>3}    "
    print(linea.rstrip())
