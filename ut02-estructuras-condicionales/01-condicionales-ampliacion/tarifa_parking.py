# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que calcule lo que hay que pagar en un parking. Pide la hora de entrada y de salida
# en formato hh:mm (el mismo día) y aplica esta tarifa:
#   - los primeros 15 minutos son gratis;
#   - después, 0,05 € por minuto hasta 2 horas;
#   - pasadas las 2 horas, 0,03 € por minuto extra;
#   - nunca se pagan más de 20 € al día.
# Si la salida es anterior a la entrada, muestra un error.

# Pedimos las horas y las separamos por los dos puntos
h1, m1 = map(int, input("Entrada (hh:mm): ").split(":"))
h2, m2 = map(int, input("Salida (hh:mm): ").split(":"))

# Pasamos todo a minutos desde medianoche para poder restar
minutos = (h2 * 60 + m2) - (h1 * 60 + m1)

# Calculamos el importe según el tramo
if minutos < 0:
    print("Error: la salida no puede ser anterior a la entrada")
else:
    if minutos <= 15:
        importe = 0
    elif minutos <= 120:
        importe = (minutos - 15) * 0.05  # Los 15 minutos gratis no se cobran
    else:
        importe = (120 - 15) * 0.05 + (minutos - 120) * 0.03
    importe = min(importe, 20)  # min aplica el tope diario

    # Mostramos el resultado
    print(f"Tiempo: {minutos // 60} h {minutos % 60} min")
    print(f"A pagar: {importe:.2f} €")
