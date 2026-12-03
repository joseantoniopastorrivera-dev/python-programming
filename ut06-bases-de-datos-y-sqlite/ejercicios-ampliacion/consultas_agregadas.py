# Autor: JAPR
# Fecha: 03/12/2026
# Con una tabla de ventas (vendedor, zona, producto, unidades, precio) en una base de datos en memoria,
# escribe consultas que respondan:
#   1. Total facturado por vendedor, de mayor a menor (SUM y GROUP BY).
#   2. Zonas con más de 1.000 € de facturación (HAVING).
#   3. Producto más vendido en unidades (ORDER BY y LIMIT).
#   4. Media, mínimo y máximo del importe de las ventas (AVG, MIN, MAX) redondeados a 2 decimales.
# Carga los datos con executemany y muestra los resultados con row_factory = sqlite3.Row
# para acceder a las columnas por su nombre.

import sqlite3

VENTAS = [
    ("Ana", "Norte", "Portátil", 2, 650.0),
    ("Ana", "Norte", "Ratón", 10, 12.5),
    ("Luis", "Sur", "Monitor", 3, 180.0),
    ("Luis", "Sur", "Ratón", 25, 12.5),
    ("Eva", "Norte", "Teclado", 8, 35.0),
    ("Eva", "Centro", "Portátil", 1, 700.0),
    ("Hugo", "Centro", "Ratón", 4, 12.5),
]

con = sqlite3.connect(":memory:")
con.row_factory = sqlite3.Row  # Cada fila se comporta como un diccionario: fila["total"]
con.execute("CREATE TABLE ventas (vendedor TEXT, zona TEXT, producto TEXT, unidades INTEGER, precio REAL)")
# executemany ejecuta la misma sentencia con cada tupla de la lista
con.executemany("INSERT INTO ventas VALUES (?, ?, ?, ?, ?)", VENTAS)

# 1. Total por vendedor
print("--1. FACTURADO POR VENDEDOR--")
por_vendedor = con.execute("""
    SELECT vendedor, SUM(unidades * precio) AS total
    FROM ventas GROUP BY vendedor ORDER BY total DESC
""").fetchall()
for fila in por_vendedor:
    print(f"  {fila['vendedor']:<6} {fila['total']:>9.2f} €")

# 2. Zonas con más de 1000 € (HAVING filtra después de agrupar; WHERE filtraría antes)
print("--2. ZONAS DE MÁS DE 1.000 €--")
zonas = con.execute("""
    SELECT zona, SUM(unidades * precio) AS total
    FROM ventas GROUP BY zona HAVING total > 1000 ORDER BY zona
""").fetchall()
for fila in zonas:
    print(f"  {fila['zona']:<7} {fila['total']:>9.2f} €")

# 3. Producto más vendido en unidades
mas_vendido = con.execute("""
    SELECT producto, SUM(unidades) AS uds FROM ventas GROUP BY producto ORDER BY uds DESC LIMIT 1
""").fetchone()
print(f"--3. MÁS VENDIDO: {mas_vendido['producto']} ({mas_vendido['uds']} unidades)")

# 4. Estadísticas de los importes
est = con.execute("""
    SELECT ROUND(AVG(unidades * precio), 2) AS media, MIN(unidades * precio) AS minimo,
           MAX(unidades * precio) AS maximo FROM ventas
""").fetchone()
print(f"--4. IMPORTES: media {est['media']} €, mínimo {est['minimo']} €, máximo {est['maximo']} €")

# Comprobaciones
assert por_vendedor[0]["vendedor"] == "Ana" and por_vendedor[0]["total"] == 1425.0
assert [z["zona"] for z in zonas] == ["Norte"]
assert mas_vendido["producto"] == "Ratón" and mas_vendido["uds"] == 39
con.close()
print("Todas las comprobaciones correctas")
