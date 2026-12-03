# Autor: JAPR
# Fecha: 03/12/2026
# Escribe una función que reciba la ruta de un fichero de texto y devuelva un diccionario con: líneas,
# palabras, caracteres, la palabra más larga y la línea más repetida. Ábrelo con "with" y encoding utf-8,
# y recórrelo línea a línea (sin read() completo). Si el fichero no existe, la función devuelve None y
# avisa, en lugar de detener el programa.
# Pruébala con un fichero temporal creado con el módulo tempfile.

import os
import tempfile


def estadisticas(ruta):
    try:
        # with cierra el fichero solo al terminar el bloque, aunque haya un error
        with open(ruta, encoding="utf-8") as f:
            lineas = palabras = caracteres = 0
            mas_larga = ""
            repeticiones = {}
            for linea in f:  # Un fichero se puede recorrer línea a línea con for
                linea = linea.rstrip("\n")
                lineas += 1
                caracteres += len(linea)
                trozos = linea.split()
                palabras += len(trozos)
                for p in trozos:
                    if len(p) > len(mas_larga):
                        mas_larga = p
                if linea.strip():
                    repeticiones[linea] = repeticiones.get(linea, 0) + 1
    except FileNotFoundError:
        print(f"No existe el fichero {ruta}")
        return None
    # max con key: la línea cuyo número de repeticiones es mayor
    repetida = max(repeticiones, key=repeticiones.get) if repeticiones else None
    return {"lineas": lineas, "palabras": palabras, "caracteres": caracteres,
            "mas_larga": mas_larga, "mas_repetida": repetida}


if __name__ == "__main__":
    # Creamos un fichero temporal; delete=False para poder abrirlo otra vez por su nombre
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as tmp:
        tmp.write("hola mundo\nesto es Python\nhola mundo\n\nprogramación orientada a objetos\nhola mundo\n")
        ruta = tmp.name

    datos = estadisticas(ruta)
    for clave, valor in datos.items():
        print(f"{clave:<13} {valor}")
    os.remove(ruta)  # Borramos el temporal

    # Comprobaciones
    assert datos["lineas"] == 6 and datos["palabras"] == 13
    assert datos["mas_larga"] == "programación" and datos["mas_repetida"] == "hola mundo"
    assert estadisticas("no-existe-12345.txt") is None
    print("Todas las comprobaciones correctas")
