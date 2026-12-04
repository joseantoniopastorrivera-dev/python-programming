# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida una fecha (día, mes y año) y diga qué día de la semana fue o será, usando la
# congruencia de Zeller (calendario gregoriano):
#   si el mes es enero o febrero, se cuenta como mes 13 o 14 del año anterior;
#   h = (d + 13(m+1)//5 + K + K//4 + J//4 + 5J) % 7, con K = año % 100 y J = año // 100;
#   h = 0 es sábado, 1 domingo, 2 lunes... 6 viernes.
# Comprueba el resultado con el módulo datetime.

# Importamos date para comprobar el resultado
from datetime import date

# Pedimos la fecha hasta que exista: con 31/2 Zeller daría un día y date() lanzaría ValueError al comprobar
while True:
    d = int(input("Día: "))
    m = int(input("Mes: "))
    a = int(input("Año: "))
    try:
        date(a, m, d)  # Solo la usamos para validar
        break
    except ValueError:
        print("Esa fecha no existe, prueba otra")

# Guardamos la fecha original para la comprobación
d0, m0, a0 = d, m, a

# Enero y febrero cuentan como meses 13 y 14 del año anterior
if m < 3:
    m += 12
    a -= 1

# Aplicamos la fórmula
k = a % 100
j = a // 100
h = (d + 13 * (m + 1) // 5 + k + k // 4 + j // 4 + 5 * j) % 7

# Traducimos h a nombre con una tupla (la posición 0 es sábado)
DIAS = ("sábado", "domingo", "lunes", "martes", "miércoles", "jueves", "viernes")
print(f"El {d0}/{m0}/{a0} es {DIAS[h]}")

# Comprobamos con datetime: weekday() da 0 para lunes, así que lo convertimos a la numeración de Zeller
control = (date(a0, m0, d0).weekday() + 2) % 7
print("Coincide con datetime" if control == h else "¡No coincide con datetime!")
