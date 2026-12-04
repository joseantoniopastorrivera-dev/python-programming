# Autor: JAPR
# Fecha: 03/12/2026
# Un número es perfecto si es igual a la suma de sus divisores propios (6 = 1 + 2 + 3), abundante si la
# suma es mayor y deficiente si es menor. Escribe un programa que pida un número y diga qué tipo es,
# mostrando sus divisores, y que después cuente cuántos hay de cada tipo hasta 10.000.

# Definimos una función para no repetir el cálculo
def suma_divisores(n):
    """Devuelve la suma de los divisores propios de n (todos menos él mismo)."""
    if n == 1:
        return 0
    suma = 1
    # Los divisores van en parejas (d y n // d): basta con llegar a la raíz cuadrada
    d = 2
    while d * d <= n:
        if n % d == 0:
            suma += d
            if d != n // d:  # En los cuadrados perfectos no sumamos dos veces la raíz
                suma += n // d
        d += 1
    return suma


# Pedimos el número y lo clasificamos
n = int(input("Número: "))
while n < 1:  # Para 0 y negativos suma_divisores daría 1 y saldrían como "abundantes"
    n = int(input("Debe ser un entero positivo. Número: "))
divisores = [d for d in range(1, n) if n % d == 0]  # Comprensión de lista
s = suma_divisores(n)
tipo = "perfecto" if s == n else "abundante" if s > n else "deficiente"
print(f"Divisores de {n}: {divisores} (suman {s}) -> {tipo}")

# Contamos los tipos hasta 10.000 con un diccionario
cuenta = {"perfecto": 0, "abundante": 0, "deficiente": 0}
perfectos = []
for i in range(1, 10001):
    s = suma_divisores(i)
    if s == i:
        cuenta["perfecto"] += 1
        perfectos.append(i)
    elif s > i:
        cuenta["abundante"] += 1
    else:
        cuenta["deficiente"] += 1
print(f"Hasta 10.000: {cuenta}")
print(f"Perfectos: {perfectos}")
