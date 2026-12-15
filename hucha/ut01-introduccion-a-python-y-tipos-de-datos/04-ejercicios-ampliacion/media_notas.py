# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que calcule la media de tres notas redondeada a dos decimales y diga si aprueba.

# Definimos una función que calcula la media
def media(n1, n2, n3):
    """Devuelve la media redondeada a dos decimales."""
    return round((n1 + n2 + n3) / 3, 2)  # En Python 3, / siempre da decimales


# Probamos con varios casos
for notas in [(5, 6, 7), (4, 4, 5), (10, 9.5, 8)]:
    m = media(*notas)  # El asterisco reparte la tupla en tres argumentos
    print(f"{notas} -> {m} {'aprobado' if m >= 5 else 'suspenso'}")

# Comprobaciones
assert media(5, 6, 7) == 6
assert media(4, 4, 5) == 4.33
assert media(10, 9.5, 8) == 9.17
print("Todas las comprobaciones correctas")
