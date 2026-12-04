# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida el radio de un círculo, la base y altura de un triángulo y los tres lados
# de otro triángulo, y calcule:
#   - el área y el perímetro del círculo (usa math.pi);
#   - el área del primer triángulo (base * altura / 2);
#   - el área del segundo con la fórmula de Herón: s = (a+b+c)/2, área = raíz(s(s-a)(s-b)(s-c)).

# Importamos el módulo math para pi y sqrt
import math

# Círculo
radio = float(input("Radio del círculo: "))
print(f"Círculo: área {math.pi * radio ** 2:.2f}, perímetro {2 * math.pi * radio:.2f}")

# Triángulo con base y altura
base = float(input("Base del triángulo: "))
altura = float(input("Altura del triángulo: "))
print(f"Triángulo: área {base * altura / 2:.2f}")

# Triángulo con tres lados: leemos los tres en una línea separados por espacios
# split() trocea el texto y map(float, ...) convierte cada trozo en número
a, b, c = map(float, input("Tres lados separados por espacios: ").split())
# Desigualdad triangular: cada lado menor que la suma de los otros dos
# (si no, s(s-a)(s-b)(s-c) sale negativo y math.sqrt lanza ValueError)
if a + b > c and a + c > b and b + c > a:
    s = (a + b + c) / 2
    area_heron = math.sqrt(s * (s - a) * (s - b) * (s - c))
    print(f"Triángulo de lados {a}, {b} y {c}: área {area_heron:.2f} (Herón)")
else:
    print(f"Con lados {a}, {b} y {c} no se puede formar un triángulo")
