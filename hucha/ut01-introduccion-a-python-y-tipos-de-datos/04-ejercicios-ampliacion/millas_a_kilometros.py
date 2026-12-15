# Autor: JAPR
# Fecha: 17/12/2026
# Escribe un programa que pase millas a kilómetros (1 milla = 1,609344 km) y kilómetros a millas.

KM_POR_MILLA = 1.609344  # Las constantes se escriben en mayúsculas por convenio


# Definimos las dos funciones de conversión
def a_km(millas):
    """Pasa millas a kilómetros."""
    return millas * KM_POR_MILLA


def a_millas(km):
    """Pasa kilómetros a millas."""
    return km / KM_POR_MILLA


# Probamos con varios casos
for millas in [1, 26.2, 100]:
    print(f"{millas} millas -> {a_km(millas):.3f} km")

# Comprobaciones
assert a_km(1) == 1.609344
assert round(a_km(100), 1) == 160.9
assert abs(a_millas(a_km(26.2)) - 26.2) < 1e-9  # Ida y vuelta
print("Todas las comprobaciones correctas")
