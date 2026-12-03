# Autor: JAPR
# Fecha: 03/12/2026
# Escribe el juego de adivinar un número del 1 al 100 en como mucho 7 intentos. Tras cada intento, el
# programa dice si el número secreto es mayor o menor. Si el jugador escribe algo que no es un número,
# se avisa y no se gasta intento. Al final se muestra el número y los intentos usados.
# Para poder probarlo, la semilla del azar se pide al principio (vacía = al azar de verdad).

# Importamos random
import random

# Preparamos el número secreto
semilla = input("Semilla (Intro para jugar de verdad): ").strip()
if semilla:
    random.seed(int(semilla))
secreto = random.randint(1, 100)  # randint incluye los dos extremos

# Damos hasta 7 intentos
intentos = 0
acertado = False
while intentos < 7 and not acertado:
    texto = input(f"Intento {intentos + 1}/7: ")
    if not texto.strip().isdigit():
        print("  Eso no es un número; no cuenta como intento")
        continue  # Volvemos al principio del bucle sin sumar el intento
    numero = int(texto)
    intentos += 1
    if numero == secreto:
        acertado = True
    elif numero < secreto:
        print("  El número secreto es MAYOR")
    else:
        print("  El número secreto es MENOR")

# Mostramos el resultado
if acertado:
    print(f"¡Acertaste! Era el {secreto} y has usado {intentos} intentos")
else:
    print(f"Se acabaron los intentos. Era el {secreto}")
