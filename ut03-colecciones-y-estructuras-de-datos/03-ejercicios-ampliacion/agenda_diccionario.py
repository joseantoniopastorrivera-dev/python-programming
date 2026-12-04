# Autor: JAPR
# Fecha: 03/12/2026
# Escribe una agenda de teléfonos con un diccionario cuyo valor es otro diccionario
# ({"Ana": {"telefono": "...", "email": "..."}}). Menú: añadir, buscar (por el principio del nombre,
# sin distinguir mayúsculas), modificar el teléfono, borrar, listar ordenado y salir.
# Al añadir, comprueba que el teléfono tiene 9 cifras y que el nombre no existe ya.


def telefono_valido(telefono):
    """Comprobación compartida por añadir y modificar: 9 cifras."""
    return len(telefono) == 9 and telefono.isdigit()


# Empezamos con dos contactos de ejemplo
agenda = {
    "Ana": {"telefono": "600111222", "email": "ana@correo.es"},
    "Luis": {"telefono": "611333444", "email": "luis@correo.es"},
}

# Repetimos el menú hasta salir
while True:
    opcion = input("\n1) Añadir 2) Buscar 3) Modificar 4) Borrar 5) Listar 0) Salir: ").strip()

    if opcion == "1":
        nombre = input("Nombre: ").strip().title()
        telefono = input("Teléfono: ").strip()
        if nombre in agenda:  # in sobre un diccionario busca entre las claves
            print("Ya existe ese contacto")
        elif not telefono_valido(telefono):
            print("El teléfono debe tener 9 cifras")
        else:
            agenda[nombre] = {"telefono": telefono, "email": input("Email: ").strip()}
            print(f"{nombre} añadido")

    elif opcion == "2":
        inicio = input("Empieza por: ").strip().lower()
        encontrados = [n for n in agenda if n.lower().startswith(inicio)]
        for n in encontrados:
            print(f"  {n}: {agenda[n]['telefono']} - {agenda[n]['email']}")
        if not encontrados:
            print("  Sin resultados")

    elif opcion == "3":
        nombre = input("Nombre: ").strip().title()
        if nombre in agenda:
            telefono = input("Nuevo teléfono: ").strip()
            if telefono_valido(telefono):  # La misma comprobación que al añadir
                agenda[nombre]["telefono"] = telefono  # Cambiamos el diccionario interno
                print("Teléfono actualizado")
            else:
                print("El teléfono debe tener 9 cifras")
        else:
            print("No existe")

    elif opcion == "4":
        nombre = input("Nombre: ").strip().title()
        # pop con un segundo argumento no da error si la clave no existe
        print("Borrado" if agenda.pop(nombre, None) else "No existe")

    elif opcion == "5":
        for nombre in sorted(agenda):  # sorted sobre un diccionario ordena sus claves
            datos = agenda[nombre]
            print(f"  {nombre:<10} {datos['telefono']}  {datos['email']}")

    elif opcion == "0":
        print(f"Agenda cerrada con {len(agenda)} contactos")
        break
    else:
        print("Opción no válida")
