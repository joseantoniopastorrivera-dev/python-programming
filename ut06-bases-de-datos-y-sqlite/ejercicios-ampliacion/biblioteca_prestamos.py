# Autor: JAPR
# Fecha: 03/12/2026
# Crea una base de datos SQLite en memoria para una biblioteca con tres tablas: socios, libros y
# prestamos (con claves ajenas). Escribe funciones para:
#   - dar de alta socios y libros;
#   - prestar un libro (solo si no está prestado; si lo está, devuelve False);
#   - devolverlo (rellena la fecha de devolución);
#   - listar los préstamos activos con un JOIN que muestre el nombre del socio y el título del libro.
# Usa siempre consultas parametrizadas (?) y activa las claves ajenas con PRAGMA foreign_keys = ON.

import sqlite3

# ":memory:" crea la base de datos en la RAM: desaparece al cerrar el programa
con = sqlite3.connect(":memory:")
con.execute("PRAGMA foreign_keys = ON")  # SQLite no comprueba las claves ajenas si no se activa

# Creamos las tablas
con.executescript("""
CREATE TABLE socios (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE libros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT);
CREATE TABLE prestamos (
    id INTEGER PRIMARY KEY,
    socio_id INTEGER NOT NULL REFERENCES socios(id),
    libro_id INTEGER NOT NULL REFERENCES libros(id),
    fecha_prestamo TEXT NOT NULL,
    fecha_devolucion TEXT
);
""")


def alta_socio(nombre):
    cur = con.execute("INSERT INTO socios (nombre) VALUES (?)", (nombre,))  # (nombre,) es una tupla de un elemento
    return cur.lastrowid  # id que SQLite ha asignado


def alta_libro(titulo, autor):
    return con.execute("INSERT INTO libros (titulo, autor) VALUES (?, ?)", (titulo, autor)).lastrowid


def prestar(socio_id, libro_id, fecha):
    # Un libro está prestado si tiene un préstamo sin fecha de devolución
    ocupado = con.execute(
        "SELECT 1 FROM prestamos WHERE libro_id = ? AND fecha_devolucion IS NULL", (libro_id,)).fetchone()
    if ocupado:
        return False
    con.execute("INSERT INTO prestamos (socio_id, libro_id, fecha_prestamo) VALUES (?, ?, ?)",
                (socio_id, libro_id, fecha))
    con.commit()
    return True


def devolver(libro_id, fecha):
    cur = con.execute("UPDATE prestamos SET fecha_devolucion = ? WHERE libro_id = ? AND fecha_devolucion IS NULL",
                      (fecha, libro_id))
    con.commit()
    return cur.rowcount == 1  # rowcount: cuántas filas ha cambiado


def prestamos_activos():
    return con.execute("""
        SELECT s.nombre, l.titulo, p.fecha_prestamo
        FROM prestamos p
        JOIN socios s ON s.id = p.socio_id
        JOIN libros l ON l.id = p.libro_id
        WHERE p.fecha_devolucion IS NULL
        ORDER BY p.fecha_prestamo
    """).fetchall()


if __name__ == "__main__":
    ana, luis = alta_socio("Ana"), alta_socio("Luis")
    quijote = alta_libro("El Quijote", "Cervantes")
    lazarillo = alta_libro("El Lazarillo", "Anónimo")

    print("Ana se lleva El Quijote:", prestar(ana, quijote, "2026-12-01"))
    print("Luis intenta El Quijote:", prestar(luis, quijote, "2026-12-02"))
    print("Luis se lleva El Lazarillo:", prestar(luis, lazarillo, "2026-12-02"))
    print("Activos:", prestamos_activos())
    print("Ana devuelve El Quijote:", devolver(quijote, "2026-12-03"))
    print("Luis ya puede llevárselo:", prestar(luis, quijote, "2026-12-03"))
    print("Activos:", prestamos_activos())

    # Probamos la clave ajena: el socio 99 no existe (usamos un libro libre para llegar al INSERT)
    platero = alta_libro("Platero y yo", "Juan Ramón Jiménez")
    try:
        prestar(99, platero, "2026-12-03")
        assert False, "Debería haber fallado la clave ajena"
    except sqlite3.IntegrityError as e:
        print("Error esperado:", e)

    # Comprobaciones
    assert prestamos_activos() == [("Luis", "El Lazarillo", "2026-12-02"), ("Luis", "El Quijote", "2026-12-03")]
    con.close()
    print("Todas las comprobaciones correctas")
