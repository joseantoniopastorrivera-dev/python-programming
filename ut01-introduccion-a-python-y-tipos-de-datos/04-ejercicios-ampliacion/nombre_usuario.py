# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que genere un nombre de usuario: la inicial del nombre, el primer apellido
# completo y la inicial del segundo, todo en minúsculas. "Ana García López" pasa a "agarcíal".

# Definimos una función que construye el usuario
def usuario(nombre_completo):
    """Devuelve el nombre de usuario en minúsculas."""
    nombre, apellido1, apellido2 = nombre_completo.lower().split()  # split corta por los espacios
    return nombre[0] + apellido1 + apellido2[0]


# Probamos con varios casos
for nombre in ["Ana García López", "Luis Pérez Ruiz", "EVA SOLA MAS"]:
    print(f"{nombre} -> {usuario(nombre)}")

# Comprobaciones
assert usuario("Ana García López") == "agarcíal"
assert usuario("Luis Pérez Ruiz") == "lpérezr"
assert usuario("EVA SOLA MAS") == "esolam"
print("Todas las comprobaciones correctas")
