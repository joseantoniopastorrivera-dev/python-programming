# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida el peso (kg) y la altura (cm) y calcule el índice de masa corporal:
# IMC = peso / altura_en_metros². Muestra el IMC con un decimal y el peso mínimo y máximo para que
# el IMC esté entre 18,5 y 24,9 con esa altura.

# Pedimos los datos; float() convierte el texto en número decimal
peso = float(input("Peso en kg: "))
altura_cm = float(input("Altura en cm: "))

# Pasamos la altura a metros
altura = altura_cm / 100

# Calculamos el IMC (** es la potencia en Python)
imc = peso / altura ** 2

# Despejamos el peso de la fórmula para los dos límites
peso_min = 18.5 * altura ** 2
peso_max = 24.9 * altura ** 2

# Mostramos el resultado con f-strings: {valor:.1f} redondea a un decimal
print(f"Tu IMC es {imc:.1f}")
print(f"Con {altura_cm:.0f} cm, el peso saludable va de {peso_min:.1f} a {peso_max:.1f} kg")
