# Autor: JAPR
# Fecha: 03/12/2026
# Lee un CSV de notas con el módulo csv usando DictReader (cada fila es un diccionario con las columnas
# de la cabecera). Calcula la media de cada alumno y la media de cada asignatura, y escribe un CSV nuevo
# con DictWriter que añada las columnas "media" y "resultado" (APTO / NO APTO).
# Las filas con notas vacías o no numéricas se saltan y se informa de ellas.

import csv
import os
import tempfile

ENTRADA = """alumno,prog,bd,lmsgi
Ana,8,9,7
Luis,4,5,3.5
Eva,,8,9
Hugo,6,7,diez
Zoe,10,9.5,9
Pepe,7
"""

# Creamos una carpeta temporal para los dos ficheros
carpeta = tempfile.mkdtemp()
ruta_entrada = os.path.join(carpeta, "notas.csv")  # os.path.join une rutas con la barra correcta
ruta_salida = os.path.join(carpeta, "notas_con_media.csv")
with open(ruta_entrada, "w", encoding="utf-8", newline="") as f:  # newline="" lo recomienda el módulo csv
    f.write(ENTRADA)

# Leemos con DictReader
validas = []
with open(ruta_entrada, encoding="utf-8", newline="") as f:
    lector = csv.DictReader(f)
    asignaturas = [c for c in lector.fieldnames if c != "alumno"]
    for fila in lector:
        try:
            notas = [float(fila[a]) for a in asignaturas]
        except (ValueError, TypeError):  # float("") y float("diez") dan ValueError; si faltan columnas, DictReader pone None y float(None) da TypeError
            print(f"Fila saltada: {fila['alumno']} tiene notas vacías, incompletas o no numéricas")
            continue
        media = sum(notas) / len(notas)
        fila["media"] = f"{media:.2f}"
        fila["resultado"] = "APTO" if media >= 5 else "NO APTO"
        validas.append(fila)

# Escribimos con DictWriter
with open(ruta_salida, "w", encoding="utf-8", newline="") as f:
    escritor = csv.DictWriter(f, fieldnames=["alumno"] + asignaturas + ["media", "resultado"])
    escritor.writeheader()
    escritor.writerows(validas)

# Mostramos el fichero generado y las medias por asignatura
with open(ruta_salida, encoding="utf-8") as f:
    print(f.read())
if not validas:
    print("No hay ninguna fila válida: no se pueden calcular medias")
for a in asignaturas if validas else []:
    media_asig = sum(float(fila[a]) for fila in validas) / len(validas)
    print(f"Media de {a}: {media_asig:.2f}")

# Limpiamos y comprobamos
os.remove(ruta_entrada)
os.remove(ruta_salida)
os.rmdir(carpeta)
assert [f["alumno"] for f in validas] == ["Ana", "Luis", "Zoe"]
assert validas[1]["resultado"] == "NO APTO"
print("Todas las comprobaciones correctas")
