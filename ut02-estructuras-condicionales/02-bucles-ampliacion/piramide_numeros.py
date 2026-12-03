# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida una altura (de 1 a 9) y dibuje con bucles:
#   a) una pirámide centrada de asteriscos;
#   b) una pirámide de números como esta (altura 4):
#         1
#        121
#       12321
#      1234321
#   c) un rombo hueco de la misma altura.

# Pedimos la altura
altura = int(input("Altura (1-9): "))

# a) Pirámide de asteriscos: en la fila i hay 2i - 1 asteriscos y altura - i espacios delante
print("\n--PIRÁMIDE--")
for i in range(1, altura + 1):
    print(" " * (altura - i) + "*" * (2 * i - 1))  # Multiplicar un texto lo repite

# b) Pirámide de números: subimos de 1 a i y bajamos de i - 1 a 1
print("\n--PIRÁMIDE DE NÚMEROS--")
for i in range(1, altura + 1):
    subida = "".join(str(k) for k in range(1, i + 1))
    bajada = "".join(str(k) for k in range(i - 1, 0, -1))  # Paso -1 para contar hacia atrás
    print(" " * (altura - i) + subida + bajada)

# c) Rombo hueco: parte de arriba y parte de abajo
print("\n--ROMBO HUECO--")
filas = list(range(1, altura + 1)) + list(range(altura - 1, 0, -1))
for i in filas:
    ancho = 2 * i - 1
    if ancho == 1:
        fila = "*"
    else:
        fila = "*" + " " * (ancho - 2) + "*"  # Solo los bordes
    print(" " * (altura - i) + fila)
