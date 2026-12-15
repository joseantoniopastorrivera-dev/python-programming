# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que pase horas, minutos y segundos a segundos totales, y al revés con divmod.

# Definimos una función que pasa a segundos
def a_segundos(h, m, s):
    """Devuelve el total de segundos."""
    return h * 3600 + m * 60 + s


# Definimos la función contraria
def a_hms(total):
    """Devuelve una tupla (horas, minutos, segundos)."""
    h, resto = divmod(total, 3600)  # divmod devuelve el cociente y el resto a la vez
    m, s = divmod(resto, 60)
    return h, m, s


# Probamos con varios casos
for h, m, s in [(1, 0, 0), (2, 30, 15), (0, 0, 59)]:
    total = a_segundos(h, m, s)
    print(f"{h:02}:{m:02}:{s:02} -> {total} s -> {a_hms(total)}")

# Comprobaciones
assert a_segundos(1, 0, 0) == 3600
assert a_segundos(2, 30, 15) == 9015
assert a_hms(9015) == (2, 30, 15)
assert a_hms(0) == (0, 0, 0)
print("Todas las comprobaciones correctas")
