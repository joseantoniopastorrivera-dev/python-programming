# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que lea números separados por espacios y calcule, sin usar el módulo statistics:
# la media, la mediana, la moda (todas si hay empate), el rango y la desviación típica.
# Después compara tus resultados con los del módulo statistics.

# Importamos statistics solo para comprobar
import statistics

# Leemos la lista de números con una comprensión
numeros = [float(x) for x in input("Números separados por espacios: ").split()]
while not numeros:  # Con la lista vacía, la media dividiría entre cero
    numeros = [float(x) for x in input("Escribe al menos un número: ").split()]

# Media: suma entre cantidad
media = sum(numeros) / len(numeros)

# Mediana: ordenamos y cogemos el central (o la media de los dos centrales)
ordenados = sorted(numeros)  # sorted devuelve una lista nueva y no toca la original
mitad = len(ordenados) // 2
if len(ordenados) % 2 == 1:
    mediana = ordenados[mitad]
else:
    mediana = (ordenados[mitad - 1] + ordenados[mitad]) / 2

# Moda: contamos con un diccionario y nos quedamos con los de máxima frecuencia
cuenta = {}
for n in numeros:
    cuenta[n] = cuenta.get(n, 0) + 1  # get devuelve 0 si la clave aún no existe
maximo = max(cuenta.values())
modas = [n for n, c in cuenta.items() if c == maximo]

# Rango y desviación típica (poblacional)
rango = max(numeros) - min(numeros)
desviacion = (sum((n - media) ** 2 for n in numeros) / len(numeros)) ** 0.5

# Mostramos el resultado
print(f"Media: {media:.2f}  Mediana: {mediana:g}  Moda: {modas}  Rango: {rango:g}  Desviación: {desviacion:.3f}")

# Comprobamos con statistics
ok = (abs(media - statistics.mean(numeros)) < 1e-9 and mediana == statistics.median(numeros)
      and sorted(modas) == sorted(statistics.multimode(numeros))
      and abs(desviacion - statistics.pstdev(numeros)) < 1e-9)
print("Coincide con el módulo statistics" if ok else "No coincide con statistics")
