# Autor: JAPR
# Fecha: 03/12/2026
# Un servidor escribe un log con líneas como "2026-12-03 10:15:02 ERROR Conexión rechazada".
# Escribe un programa que lea el log y:
#   - cuente las líneas de cada nivel (INFO, WARNING, ERROR);
#   - guarde en otro fichero solo los ERROR entre dos horas dadas;
#   - diga en qué hora del día hubo más errores.
# Usa datetime.strptime para convertir el texto en fecha y compararlas. Las líneas mal formadas se cuentan
# aparte.

import os
import tempfile
from datetime import datetime

LOG = """2026-12-03 08:59:10 INFO Arranque del servidor
2026-12-03 09:05:44 WARNING Memoria al 80 %
2026-12-03 09:12:01 ERROR Conexión rechazada desde 10.0.0.7
2026-12-03 09:40:33 ERROR Tiempo de espera agotado
línea estropeada sin formato
2026-12-03 10:02:15 INFO Copia de seguridad completada
2026-12-03 10:30:00 ERROR Disco casi lleno
2026-12-03 11:45:09 ERROR Conexión rechazada desde 10.0.0.9
"""
DESDE = datetime(2026, 12, 3, 9, 0)
HASTA = datetime(2026, 12, 3, 11, 0)

# Escribimos el log en un fichero temporal
carpeta = tempfile.mkdtemp()
ruta_log = os.path.join(carpeta, "servidor.log")
ruta_errores = os.path.join(carpeta, "errores.log")
with open(ruta_log, "w", encoding="utf-8") as f:
    f.write(LOG)

# Leemos y filtramos a la vez: abrimos los dos ficheros en el mismo with
niveles = {}
por_hora = {}
mal_formadas = 0
with open(ruta_log, encoding="utf-8") as entrada, open(ruta_errores, "w", encoding="utf-8") as salida:
    for linea in entrada:
        partes = linea.split(maxsplit=3)  # Como mucho 4 trozos: fecha, hora, nivel y mensaje
        try:
            momento = datetime.strptime(partes[0] + " " + partes[1], "%Y-%m-%d %H:%M:%S")
            nivel = partes[2]
        except (ValueError, IndexError):  # Capturamos dos tipos de error con una tupla
            mal_formadas += 1
            continue
        niveles[nivel] = niveles.get(nivel, 0) + 1
        if nivel == "ERROR":
            por_hora[momento.hour] = por_hora.get(momento.hour, 0) + 1
            if DESDE <= momento <= HASTA:  # Las fechas se comparan como números
                salida.write(linea)

# Mostramos los resultados
print("Líneas por nivel:", niveles, "| mal formadas:", mal_formadas)
hora_pico = max(por_hora, key=por_hora.get)
print(f"Hora con más errores: {hora_pico}:00 ({por_hora[hora_pico]} errores)")
with open(ruta_errores, encoding="utf-8") as f:
    errores = f.readlines()
print(f"Errores entre {DESDE:%H:%M} y {HASTA:%H:%M}:")
print("".join(errores), end="")

# Limpiamos y comprobamos
os.remove(ruta_log)
os.remove(ruta_errores)
os.rmdir(carpeta)
assert niveles == {"INFO": 2, "WARNING": 1, "ERROR": 4} and mal_formadas == 1
assert len(errores) == 3 and hora_pico == 9
print("Todas las comprobaciones correctas")
