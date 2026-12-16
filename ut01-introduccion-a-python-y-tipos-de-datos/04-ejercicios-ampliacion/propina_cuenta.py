# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que reparta la cuenta de un restaurante entre varias personas añadiendo una propina.

# Definimos una función que calcula lo que paga cada uno
def por_persona(total, personas, propina=10):
    """Devuelve lo que paga cada persona, redondeado al céntimo."""
    return round(total * (1 + propina / 100) / personas, 2)


# Probamos con varios casos
for total, personas, propina in [(100, 4, 10), (60, 3, 0), (87.5, 5, 15)]:
    print(f"{total} € entre {personas} con {propina} % -> {por_persona(total, personas, propina)} € cada uno")

# Comprobaciones
assert por_persona(100, 4) == 27.5
assert por_persona(60, 3, 0) == 20
assert por_persona(87.5, 5, 15) == 20.12
print("Todas las comprobaciones correctas")
