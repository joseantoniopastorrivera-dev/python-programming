# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que calcule el precio final con IVA (21 % por defecto) y lo muestre con dos decimales.

# Definimos una función con un parámetro por defecto
def con_iva(precio, iva=21):
    """Devuelve el precio con el IVA aplicado, redondeado al céntimo."""
    return round(precio * (1 + iva / 100), 2)


# Probamos con varios casos
for precio, iva in [(100, 21), (50, 10), (19.99, 4)]:
    print(f"{precio:.2f} € con IVA del {iva} % -> {con_iva(precio, iva):.2f} €")

# Comprobaciones
assert con_iva(100) == 121
assert con_iva(50, 10) == 55
assert con_iva(19.99, 4) == 20.79
print("Todas las comprobaciones correctas")
