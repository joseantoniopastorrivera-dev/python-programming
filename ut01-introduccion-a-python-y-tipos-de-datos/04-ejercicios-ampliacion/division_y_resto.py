# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que muestre la división entera (//), el resto (%) y divmod con positivos y negativos.
# En Python, // redondea hacia abajo, así que -7 // 2 da -4 y no -3.

# Probamos con varios casos
casos = [(7, 2), (-7, 2), (7, -2), (10, 5)]
for a, b in casos:
    print(f"{a} // {b} = {a // b}, {a} % {b} = {a % b}, divmod = {divmod(a, b)}")

# Comprobaciones: siempre se cumple dividendo = cociente * divisor + resto
for a, b in casos:
    assert (a // b) * b + a % b == a
assert -7 // 2 == -4 and -7 % 2 == 1
assert divmod(7, -2) == (-4, -1)
print("Todas las comprobaciones correctas")
