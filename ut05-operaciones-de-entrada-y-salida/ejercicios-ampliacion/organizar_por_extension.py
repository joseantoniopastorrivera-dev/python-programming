# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que ordene una carpeta de descargas: mueve cada fichero a una subcarpeta según su
# tipo (Documentos para .pdf/.docx/.txt, Imagenes para .jpg/.png, Codigo para .py/.java y Otros para el
# resto). Si ya existe un fichero con ese nombre en el destino, añade "_1", "_2"... al nombre.
# Al final muestra un resumen. Usa pathlib (Path) en lugar de os.path.
# Trabaja sobre una carpeta temporal con ficheros vacíos de prueba.

import shutil
import tempfile
from pathlib import Path

TIPOS = {
    "Documentos": {".pdf", ".docx", ".txt"},
    "Imagenes": {".jpg", ".png"},
    "Codigo": {".py", ".java"},
}


def carpeta_para(fichero):
    """Devuelve el nombre de la subcarpeta según la extensión (en minúsculas)."""
    for carpeta, extensiones in TIPOS.items():
        if fichero.suffix.lower() in extensiones:  # suffix es la extensión con el punto
            return carpeta
    return "Otros"


def destino_libre(destino):
    """Si el fichero ya existe, busca un nombre libre añadiendo _1, _2..."""
    n = 1
    libre = destino
    while libre.exists():
        libre = destino.with_name(f"{destino.stem}_{n}{destino.suffix}")  # stem = nombre sin extensión
        n += 1
    return libre


def organizar(raiz):
    resumen = {}
    # iterdir recorre lo que hay en la carpeta; list() lo copia antes de empezar a mover cosas
    for fichero in list(raiz.iterdir()):
        if not fichero.is_file():
            continue
        sub = raiz / carpeta_para(fichero)  # El operador / une rutas en pathlib
        sub.mkdir(exist_ok=True)            # exist_ok: no da error si ya existe
        final = destino_libre(sub / fichero.name)
        fichero.rename(final)
        resumen[sub.name] = resumen.get(sub.name, 0) + 1
    return resumen


if __name__ == "__main__":
    raiz = Path(tempfile.mkdtemp())
    # Creamos ficheros vacíos de prueba, uno con la extensión en mayúsculas
    for nombre in ["tema1.pdf", "foto.JPG", "Main.java", "script.py", "notas.txt", "video.mp4", "logo.png"]:
        (raiz / nombre).touch()
    # Un "notas.txt" ya en Documentos para provocar el choque de nombres
    (raiz / "Documentos").mkdir()
    (raiz / "Documentos" / "notas.txt").touch()

    resumen = organizar(raiz)
    print("Resumen:", resumen)
    for ruta in sorted(raiz.rglob("*")):  # rglob recorre también las subcarpetas
        if ruta.is_file():
            print("  ", ruta.relative_to(raiz))

    # Comprobaciones y limpieza
    assert resumen == {"Documentos": 2, "Imagenes": 2, "Codigo": 2, "Otros": 1}
    assert (raiz / "Documentos" / "notas_1.txt").exists()
    shutil.rmtree(raiz)  # Borramos la carpeta temporal con todo su contenido
    print("Todas las comprobaciones correctas")
