# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que diga cuál es el mayor de tres números usando if-elif-else,
# y compruebe que coincide con la función max.

# Definimos una función con condicionales
def mayor(a, b, c):
    """Devuelve el mayor de los tres."""
    if a >= b and a >= c:
        return a
    elif b >= c:  # Si llegamos aquí, a no es el mayor
        return b
    else:
        return c


# Probamos con varios casos
casos = [(1, 5, 3), (9, 2, 9), (-1, -5, -3), (2, 2, 2)]
for a, b, c in casos:
    print(f"{a}, {b}, {c} -> {mayor(a, b, c)}")

# Comprobaciones
for caso in casos:
    assert mayor(*caso) == max(caso)
print("Todas las comprobaciones correctas")
