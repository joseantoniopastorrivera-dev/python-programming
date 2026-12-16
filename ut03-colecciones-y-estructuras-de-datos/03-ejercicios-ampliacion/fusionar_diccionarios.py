# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que junte el stock de dos almacenes (diccionarios producto -> unidades)
# sumando las unidades de los productos que están en los dos. Compáralo con el operador |,
# que no suma: se queda con el valor del segundo.

# Definimos una función que fusiona sumando
def fusionar(a, b):
    """Devuelve un diccionario con las unidades de a y b sumadas."""
    resultado = dict(a)  # Copiamos para no modificar el original
    for producto, unidades in b.items():
        resultado[producto] = resultado.get(producto, 0) + unidades
    return resultado


# Probamos con un caso
madrid = {"tornillos": 100, "tuercas": 50}
toledo = {"tuercas": 30, "arandelas": 80}
print(f"Sumando: {fusionar(madrid, toledo)}")
print(f"Con |:   {madrid | toledo}")

# Comprobaciones
assert fusionar(madrid, toledo) == {"tornillos": 100, "tuercas": 80, "arandelas": 80}
assert (madrid | toledo)["tuercas"] == 30
assert madrid == {"tornillos": 100, "tuercas": 50}  # El original no ha cambiado
print("Todas las comprobaciones correctas")
