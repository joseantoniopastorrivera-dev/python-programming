# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que calcule la letra del DNI (el resto de dividir entre 23 indica la posición
# en "TRWAGMYFPDXBNJZSQVHLCKE") y que valide un DNI completo de 8 cifras y letra.

LETRAS = "TRWAGMYFPDXBNJZSQVHLCKE"


# Definimos una función que calcula la letra
def letra(numero):
    """Devuelve la letra de control del número."""
    return LETRAS[numero % 23]


# Definimos una función que valida el DNI completo
def es_valido(dni):
    """Devuelve True si son 8 cifras y la letra correcta."""
    return len(dni) == 9 and dni[:8].isdigit() and dni[8].upper() == letra(int(dni[:8]))


# Probamos con varios casos
for dni in ["12345678Z", "12345678z", "12345678A", "1234567Z"]:
    print(f"{dni} -> {es_valido(dni)}")

# Comprobaciones
assert letra(12345678) == "Z" and letra(0) == "T" and letra(11111111) == "H"
assert es_valido("12345678Z") and es_valido("12345678z")
assert not es_valido("12345678A") and not es_valido("1234567Z") and not es_valido("1234567AZ")
print("Todas las comprobaciones correctas")
