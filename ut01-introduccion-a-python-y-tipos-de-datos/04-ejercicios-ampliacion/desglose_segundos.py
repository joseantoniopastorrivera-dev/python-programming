# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida una cantidad de segundos y la muestre en días, horas, minutos y segundos,
# y también en formato hh:mm:ss (las horas pueden pasar de 24 en este formato).
# Ejemplo: 100000 s -> 1 días, 3 h, 46 min, 40 s -> 27:46:40

# Pedimos los segundos; int() convierte el texto en número entero
total = int(input("Segundos: "))

# Usamos // (división entera) y % (resto) para ir sacando cada unidad
dias = total // 86400        # Un día tiene 24 * 60 * 60 = 86400 segundos
resto = total % 86400
horas = resto // 3600
resto = resto % 3600
minutos = resto // 60
segundos = resto % 60

# divmod hace // y % a la vez y devuelve las dos cosas: lo usamos para el formato hh:mm:ss
horas_totales, resto2 = divmod(total, 3600)
mm, ss = divmod(resto2, 60)

# Mostramos el resultado; {:02d} rellena con un cero a la izquierda
print(f"{dias} días, {horas} h, {minutos} min, {segundos} s")
print(f"{horas_totales:02d}:{mm:02d}:{ss:02d}")
