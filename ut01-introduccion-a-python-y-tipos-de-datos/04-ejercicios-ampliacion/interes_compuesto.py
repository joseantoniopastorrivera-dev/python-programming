# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida un capital inicial, un interés anual (%) y un número de años, y calcule
# el capital final con interés compuesto: final = capital * (1 + interes/100) ** años.
# Muestra también cuánto se ha ganado y compáralo con el interés simple: capital * interes/100 * años.

# Pedimos los datos
capital = float(input("Capital inicial (€): "))
interes = float(input("Interés anual (%): "))
anios = int(input("Años: "))

# Calculamos con las dos fórmulas
compuesto = capital * (1 + interes / 100) ** anios
simple = capital + capital * interes / 100 * anios

# Mostramos el resultado; {:,.2f} pone separador de miles
print(f"Interés compuesto: {compuesto:,.2f} € (ganas {compuesto - capital:,.2f} €)")
print(f"Interés simple:    {simple:,.2f} € (ganas {simple - capital:,.2f} €)")
print(f"Diferencia a favor del compuesto: {compuesto - simple:,.2f} €")
