# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que resuelva la ecuación ax² + bx + c = 0 pidiendo a, b y c. Tiene que tratar todos
# los casos: si a = 0 es de primer grado (y si además b = 0, no tiene solución o tiene infinitas);
# si el discriminante (b² - 4ac) es positivo hay dos soluciones, si es cero una doble y si es negativo
# dos soluciones complejas (muéstralas como parte real ± parte imaginaria i).

# Importamos math para la raíz cuadrada
import math

# Pedimos los coeficientes
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

# Caso de primer grado
if a == 0:
    if b == 0:
        print("Infinitas soluciones" if c == 0 else "No tiene solución")
    else:
        print(f"Ecuación de primer grado: x = {-c / b:g}")  # :g quita los ceros sobrantes
else:
    # Caso de segundo grado: miramos el discriminante
    d = b ** 2 - 4 * a * c
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        print(f"Dos soluciones reales: x1 = {x1:g}, x2 = {x2:g}")
    elif d == 0:
        print(f"Una solución doble: x = {-b / (2 * a):g}")
    else:
        real = -b / (2 * a)
        imaginaria = math.sqrt(-d) / (2 * a)  # Cambiamos el signo de d para poder hacer la raíz
        print(f"Soluciones complejas: x = {real:g} ± {abs(imaginaria):g}i")
