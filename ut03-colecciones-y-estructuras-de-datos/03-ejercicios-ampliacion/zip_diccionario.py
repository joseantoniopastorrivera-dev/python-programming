# Autor: JAPR
# Fecha: 16/12/2026
# Escribe un programa que construya un diccionario a partir de una lista de claves y otra de valores
# con zip, y muestre qué pasa si las listas tienen distinto tamaño.

# Declaramos los datos
campos = ["nombre", "edad", "ciudad"]
valores = ["Ana", 20, "Madrid"]

# Construimos el diccionario de dos formas
con_zip = dict(zip(campos, valores))
con_bucle = {}
for i in range(len(campos)):
    con_bucle[campos[i]] = valores[i]
print(con_zip)

# Si una lista es más corta, zip se para en la más corta
incompleto = dict(zip(campos, ["Luis", 22]))
print(f"Con una lista más corta: {incompleto}")

# Comprobaciones
assert con_zip == con_bucle == {"nombre": "Ana", "edad": 20, "ciudad": "Madrid"}
assert incompleto == {"nombre": "Luis", "edad": 22}
assert list(zip(*con_zip.items())) == [tuple(campos), tuple(valores)]  # zip(*...) deshace el emparejamiento
print("Todas las comprobaciones correctas")
