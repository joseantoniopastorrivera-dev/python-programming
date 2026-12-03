# Autor: JAPR
# Fecha: 03/12/2026
# Simula transferencias entre cuentas bancarias en SQLite. Una transferencia son dos UPDATE (restar en una
# cuenta y sumar en otra) que deben hacerse los dos o ninguno: es una transacción.
#   - La tabla cuentas tiene un CHECK (saldo >= 0), así que dejar una cuenta en negativo falla.
#   - Usa la conexión como gestor de contexto ("with con:"): hace commit si todo va bien y rollback si
#     salta una excepción.
#   - Guarda cada transferencia correcta en una tabla de movimientos.
# Comprueba que, tras una transferencia fallida, los saldos no han cambiado y el dinero total es el mismo.

import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE cuentas (iban TEXT PRIMARY KEY, titular TEXT, saldo REAL CHECK (saldo >= 0));
CREATE TABLE movimientos (id INTEGER PRIMARY KEY, origen TEXT, destino TEXT, importe REAL);
INSERT INTO cuentas VALUES ('ES01', 'Ana', 500), ('ES02', 'Luis', 100), ('ES03', 'Eva', 0);
""")


def saldos():
    return dict(con.execute("SELECT iban, saldo FROM cuentas ORDER BY iban").fetchall())


def transferir(origen, destino, importe):
    if importe <= 0:
        raise ValueError("El importe debe ser positivo")
    try:
        with con:  # Abre una transacción: commit al salir bien, rollback si hay excepción
            dest = con.execute("UPDATE cuentas SET saldo = saldo + ? WHERE iban = ?", (importe, destino))
            if dest.rowcount == 0:
                raise LookupError(f"La cuenta {destino} no existe")
            cur =con.execute("UPDATE cuentas SET saldo = saldo - ? WHERE iban = ?", (importe, origen))
            if cur.rowcount == 0:
                raise LookupError(f"La cuenta {origen} no existe")
            con.execute("INSERT INTO movimientos (origen, destino, importe) VALUES (?, ?, ?)",
                        (origen, destino, importe))
        return True
    except sqlite3.IntegrityError:
        # El CHECK ha fallado: el with ya ha deshecho también la suma en la cuenta de destino
        print(f"  Rechazada: {origen} no tiene {importe} €")
        return False
    except LookupError as e:
        print(f"  Rechazada: {e}")
        return False


if __name__ == "__main__":
    total_inicial = sum(saldos().values())
    print("Saldos iniciales:", saldos())

    print("Ana -> Eva 200 €:", transferir("ES01", "ES03", 200))
    print("Luis -> Ana 150 €:", transferir("ES02", "ES01", 150))  # Luis solo tiene 100
    print("Cuenta inventada -> Ana 10 €:", transferir("ES99", "ES01", 10))
    assert transferir("ES01", "ES99", 10) is False  # Destino inventado: no se pierde dinero
    print("Saldos finales:", saldos())
    print("Movimientos:", con.execute("SELECT origen, destino, importe FROM movimientos").fetchall())

    # Comprobaciones: la transferencia fallida no deja rastro y el dinero total se conserva
    assert saldos() == {"ES01": 300, "ES02": 100, "ES03": 200}
    assert sum(saldos().values()) == total_inicial
    assert con.execute("SELECT COUNT(*) FROM movimientos").fetchone()[0] == 1
    con.close()
    print("Todas las comprobaciones correctas")
