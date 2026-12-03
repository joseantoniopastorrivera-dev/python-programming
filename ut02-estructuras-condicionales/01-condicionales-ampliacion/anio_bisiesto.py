# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida un año y diga si es bisiesto. Un año es bisiesto si es divisible entre 4,
# salvo que sea divisible entre 100; aunque los divisibles entre 400 sí lo son.
# Ejemplos: 2024 sí, 1900 no, 2000 sí, 2026 no. Explica en la salida qué regla se ha aplicado.

# Pedimos el año
anio = int(input("Año: "))

# Comprobamos las reglas de la más concreta a la más general
if anio % 400 == 0:
    print(f"{anio} es bisiesto (divisible entre 400)")
elif anio % 100 == 0:
    print(f"{anio} no es bisiesto (divisible entre 100 pero no entre 400)")
elif anio % 4 == 0:
    print(f"{anio} es bisiesto (divisible entre 4 y no entre 100)")
else:
    print(f"{anio} no es bisiesto (no es divisible entre 4)")

# La misma condición en una sola expresión booleana, para comparar
bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(f"Con una sola expresión: {bisiesto}")
