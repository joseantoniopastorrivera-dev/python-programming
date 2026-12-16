# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que calcule el coste de un envío: hasta 1 kg cuesta 5 €, hasta 5 kg 8 €
# y a partir de ahí 8 € más 1 € por kilo extra. Los envíos internacionales cuestan el doble.

# Definimos una función que calcula la tarifa
def tarifa(peso, internacional=False):
    """Devuelve el coste del envío en euros."""
    if peso <= 1:
        coste = 5
    elif peso <= 5:
        coste = 8
    else:
        coste = 8 + (peso - 5)
    if internacional:
        coste *= 2
    return coste


# Probamos con varios casos
for peso, inter in [(0.5, False), (3, False), (8, False), (3, True)]:
    print(f"{peso} kg {'internacional' if inter else 'nacional'} -> {tarifa(peso, inter)} €")

# Comprobaciones
assert tarifa(0.5) == 5 and tarifa(1) == 5
assert tarifa(3) == 8 and tarifa(8) == 11
assert tarifa(3, internacional=True) == 16  # Argumento por nombre: se lee mejor
print("Todas las comprobaciones correctas")
