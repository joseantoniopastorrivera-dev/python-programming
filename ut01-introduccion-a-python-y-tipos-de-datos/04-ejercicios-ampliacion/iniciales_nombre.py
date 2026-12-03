# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida un nombre completo y muestre:
#   - las iniciales en mayúscula con punto (José Antonio Pastor -> J.A.P.);
#   - el nombre con la primera letra de cada palabra en mayúscula;
#   - un nombre de usuario: inicial del nombre + primer apellido, en minúsculas (con dos apellidos,
#     el primer apellido es la penúltima palabra; con uno solo, la última);
#   - cuántas vocales tiene.

# Pedimos el nombre y quitamos espacios sobrantes de los extremos
nombre = input("Nombre completo: ").strip()

# split() sin argumentos separa por cualquier cantidad de espacios
partes = nombre.split()

# Iniciales: recorremos las partes con una comprensión y las unimos con join
iniciales = "".join(p[0].upper() + "." for p in partes)

# title() pone en mayúscula la primera letra de cada palabra; volvemos a unir con un solo espacio
bonito = " ".join(partes).title()

# Usuario: el índice -2 es la penúltima palabra y el -1 la última
apellido = partes[-2] if len(partes) >= 3 else partes[-1]
usuario = (partes[0][0] + apellido).lower()

# Contamos vocales (con y sin tilde) recorriendo el texto en minúsculas
vocales = sum(1 for letra in nombre.lower() if letra in "aeiouáéíóúü")

# Mostramos el resultado
print(f"Iniciales: {iniciales}")
print(f"Bonito:    {bonito}")
print(f"Usuario:   {usuario}")
print(f"Vocales:   {vocales}")
