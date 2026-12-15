# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que sume la serie armónica 1 + 1/2 + 1/3 + ... hasta que la suma pase de un objetivo,
# y diga cuántos términos hacen falta. La serie crece sin límite, pero muy despacio.

# Definimos una función que cuenta los términos
def terminos_para(objetivo):
    """Devuelve cuántos términos hacen falta para superar el objetivo."""
    suma, n = 0, 0
    while suma <= objetivo:
        n += 1
        suma += 1 / n
    return n


# Probamos con varios objetivos
for objetivo in [1, 2, 3, 5, 10]:
    print(f"Para pasar de {objetivo} hacen falta {terminos_para(objetivo)} términos")

# Comprobaciones
assert terminos_para(2) == 4    # 1 + 1/2 + 1/3 + 1/4 = 2,08
assert terminos_para(3) == 11
assert terminos_para(5) == 83
print("Todas las comprobaciones correctas")
