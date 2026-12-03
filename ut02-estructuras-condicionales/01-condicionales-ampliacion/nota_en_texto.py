# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida la nota de un examen (de 0 a 10, con decimales) y muestre su calificación:
# Insuficiente (< 5), Suficiente (< 6), Bien (< 7), Notable (< 9) y Sobresaliente (9 o más).
# Si la nota es un 10, añade "con Matrícula de Honor". Si la nota está fuera de rango, muestra un error.
# Resuélvelo con if/elif y otra vez con match (Python 3.10 o superior) sobre la parte entera de la nota.

# Pedimos la nota; admitimos coma decimal cambiándola por punto
nota = float(input("Nota: ").replace(",", "."))

# Versión con if / elif
if nota < 0 or nota > 10:
    calificacion = "Error: la nota debe estar entre 0 y 10"
elif nota < 5:
    calificacion = "Insuficiente"
elif nota < 6:
    calificacion = "Suficiente"
elif nota < 7:
    calificacion = "Bien"
elif nota < 9:
    calificacion = "Notable"
else:
    calificacion = "Sobresaliente"
    if nota == 10:
        calificacion += " con Matrícula de Honor"
print(f"if/elif -> {calificacion}")

# Versión con match: comparamos la parte entera con varios patrones
match int(nota):
    case _ if nota < 0 or nota > 10:  # Guarda: int() trunca (-0.5 -> 0, 10.5 -> 10), así que el rango va primero
        texto = "Fuera de rango"
    case 0 | 1 | 2 | 3 | 4:  # | significa "o"
        texto = "Insuficiente"
    case 5:
        texto = "Suficiente"
    case 6:
        texto = "Bien"
    case 7 | 8:
        texto = "Notable"
    case 9 | 10:
        texto = "Sobresaliente"
    case _:  # _ recoge cualquier otro valor
        texto = "Fuera de rango"
print(f"match   -> {texto}")
