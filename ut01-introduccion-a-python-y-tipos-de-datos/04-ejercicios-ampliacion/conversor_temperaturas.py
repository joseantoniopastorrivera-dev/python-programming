# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida una temperatura en grados Celsius y la muestre en Fahrenheit y en Kelvin.
# Después pide una en Fahrenheit y pásala a Celsius.
# Fórmulas: F = C * 9/5 + 32   K = C + 273.15   C = (F - 32) * 5/9

# Pedimos los grados Celsius
celsius = float(input("Temperatura en ºC: "))

# Convertimos a las otras dos escalas
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15

# Mostramos el resultado
print(f"{celsius} ºC = {fahrenheit:.2f} ºF = {kelvin:.2f} K")

# Pedimos los grados Fahrenheit y hacemos la conversión inversa
f = float(input("Temperatura en ºF: "))
c = (f - 32) * 5 / 9  # Los paréntesis son necesarios: primero restamos y luego multiplicamos
print(f"{f} ºF = {c:.2f} ºC")
