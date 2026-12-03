# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que cuente cuántas veces aparece cada palabra de un texto, sin distinguir mayúsculas
# y quitando signos de puntuación. Muestra las 5 más frecuentes con una barra de almohadillas, ignorando
# las palabras vacías (el, la, de, que, y, a, en, un...). Hazlo con un diccionario y compruébalo con
# collections.Counter.

# Importamos Counter solo para comprobar
from collections import Counter

# Declaramos el texto y las palabras que no nos interesan
TEXTO = """En un lugar de la Mancha, de cuyo nombre no quiero acordarme, no ha mucho tiempo que vivía
un hidalgo de los de lanza en astillero, adarga antigua, rocín flaco y galgo corredor. Una olla de algo
más vaca que carnero, salpicón las más noches, duelos y quebrantos los sábados, lentejas los viernes,
algún palomino de añadidura los domingos, consumían las tres partes de su hacienda."""
VACIAS = {"el", "la", "los", "las", "de", "que", "y", "a", "en", "un", "una", "no", "su", "ha"}

# Limpiamos el texto: minúsculas y fuera los signos
limpio = TEXTO.lower()
for signo in ".,;:¡!¿?":
    limpio = limpio.replace(signo, " ")
palabras = [p for p in limpio.split() if p not in VACIAS]

# Contamos con un diccionario
frecuencias = {}
for p in palabras:
    frecuencias[p] = frecuencias.get(p, 0) + 1

# Ordenamos por frecuencia (de mayor a menor) y, si empatan, alfabéticamente
# key recibe una función: aquí una lambda que devuelve la tupla (-frecuencia, palabra)
top = sorted(frecuencias.items(), key=lambda par: (-par[1], par[0]))[:5]

# Mostramos el top 5
print("--LAS 5 PALABRAS MÁS FRECUENTES--")
for palabra, veces in top:
    print(f"{palabra:<10} {'#' * veces} {veces}")

# Comprobamos con Counter
assert frecuencias == dict(Counter(palabras))
assert top[0] == ("más", 2)  # "más" es la única que se repite fuera de las vacías
print("Todas las comprobaciones correctas")
