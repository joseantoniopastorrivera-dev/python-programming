# Autor: JAPR
# Fecha: 03/12/2026
# Escribe el juego de piedra, papel o tijera contra el ordenador. El jugador escribe su jugada (admite
# mayúsculas y espacios), el ordenador elige al azar y el programa dice quién gana.
# Para que se pueda probar, si se escribe un número después de la jugada ("piedra 7") se usa como semilla
# del azar.

# Importamos random para la jugada del ordenador
import random

# Declaramos las jugadas y qué gana a qué en un diccionario
JUGADAS = ("piedra", "papel", "tijera")
GANA_A = {"piedra": "tijera", "papel": "piedra", "tijera": "papel"}

# Pedimos la jugada y separamos la semilla si la hay
entrada = input("¿Piedra, papel o tijera? ").strip().lower().split()
jugador = entrada[0] if entrada else ""
if len(entrada) > 1 and entrada[1].isdigit():  # isdigit dice si el texto son solo cifras
    random.seed(int(entrada[1]))

# Comprobamos que la jugada es válida
if jugador not in JUGADAS:
    print(f"'{jugador}' no es una jugada válida")
else:
    # El ordenador elige una jugada al azar
    ordenador = random.choice(JUGADAS)
    print(f"Tú: {jugador} - Ordenador: {ordenador}")

    # Decidimos el resultado
    if jugador == ordenador:
        print("Empate")
    elif GANA_A[jugador] == ordenador:
        print(f"Ganas: {jugador} gana a {ordenador}")
    else:
        print(f"Pierdes: {ordenador} gana a {jugador}")
