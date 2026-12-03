# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida una fecha en formato dd/mm/aaaa y diga si es válida. Si no lo es, explica
# el motivo: formato incorrecto, mes inexistente o día que no existe en ese mes (teniendo en cuenta los
# bisiestos). Si es válida, muestra la fecha con el nombre del mes ("3 de diciembre de 2026").

# Declaramos los nombres de los meses (la posición 0 queda vacía para que enero sea la 1)
MESES = ("", "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
         "octubre", "noviembre", "diciembre")

# Pedimos la fecha y la troceamos
texto = input("Fecha (dd/mm/aaaa): ").strip()
partes = texto.split("/")

# Comprobamos el formato: tres partes y todas numéricas
if len(partes) != 3 or not all(p.isdigit() for p in partes):
    print("Formato incorrecto: usa dd/mm/aaaa")
else:
    dia, mes, anio = int(partes[0]), int(partes[1]), int(partes[2])
    # Calculamos los días que tiene el mes
    if mes in (4, 6, 9, 11):
        dias_mes = 30
    elif mes == 2:
        bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
        dias_mes = 29 if bisiesto else 28
    else:
        dias_mes = 31
    # Validamos el mes y el día
    if not 1 <= mes <= 12:
        print(f"El mes {mes} no existe")
    elif not 1 <= dia <= dias_mes:
        print(f"{MESES[mes].capitalize()} de {anio} solo tiene {dias_mes} días")
    else:
        print(f"Fecha válida: {dia} de {MESES[mes]} de {anio}")
