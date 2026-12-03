# Autor: JAPR
# Fecha: 03/12/2026
# Tres grupos de alumnos se apuntan a actividades extraescolares. Con conjuntos, responde:
#   - quiénes hacen fútbol y ajedrez (intersección);
#   - quiénes hacen al menos una actividad (unión);
#   - quiénes hacen fútbol pero no teatro (diferencia);
#   - quiénes hacen exactamente una de fútbol o ajedrez (diferencia simétrica);
#   - quiénes de la clase no hacen ninguna;
#   - si todos los de ajedrez están en la clase (subconjunto).

# Declaramos los conjuntos (las llaves sin pares clave:valor crean un set)
clase = {"Ana", "Luis", "Eva", "Hugo", "Zoe", "Iker", "Sara", "Pablo"}
futbol = {"Luis", "Hugo", "Sara", "Pablo"}
ajedrez = {"Ana", "Hugo", "Iker", "Pablo"}
teatro = {"Eva", "Sara", "Ana"}

# Calculamos cada operación con su operador
ambos = futbol & ajedrez            # & = intersección
alguna = futbol | ajedrez | teatro  # | = unión
futbol_no_teatro = futbol - teatro  # - = diferencia
solo_una = futbol ^ ajedrez         # ^ = diferencia simétrica
ninguna = clase - alguna

# Mostramos los resultados ordenados para que se lean mejor
print("Fútbol y ajedrez:         ", sorted(ambos))
print("Al menos una actividad:   ", sorted(alguna))
print("Fútbol pero no teatro:    ", sorted(futbol_no_teatro))
print("Solo fútbol o solo ajedrez:", sorted(solo_una))
print("Ninguna actividad:        ", sorted(ninguna))
print("Ajedrez ⊆ clase:          ", ajedrez <= clase)  # <= es "es subconjunto de"

# Comprobaciones
assert ambos == {"Hugo", "Pablo"}
assert ninguna == {"Zoe"}
assert solo_una == {"Luis", "Sara", "Ana", "Iker"}
print("Todas las comprobaciones correctas")
