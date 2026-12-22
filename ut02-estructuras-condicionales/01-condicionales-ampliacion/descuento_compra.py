# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que aplique un descuento según el importe: 0 % por debajo de 50 €, 5 % desde 50 €,
# 10 % desde 100 € y 15 % desde 200 €. Devuelve el importe final redondeado al céntimo.

# Definimos una función que aplica el descuento
def con_descuento(importe):
    """Devuelve el importe tras el descuento."""
    if importe >= 200:  # Empezamos por el tramo más alto para que cada elif sea el siguiente
        descuento = 15
    elif importe >= 100:
        descuento = 10
    elif importe >= 50:
        descuento = 5
    else:
        descuento = 0
    return round(importe * (1 - descuento / 100), 2)


# Probamos con varios casos
for importe in [30, 50, 150, 200]:
    print(f"{importe} € -> {con_descuento(importe)} €")

# Comprobaciones
assert con_descuento(30) == 30
assert con_descuento(50) == 47.5
assert con_descuento(150) == 135
assert con_descuento(200) == 170
print("Todas las comprobaciones correctas")
