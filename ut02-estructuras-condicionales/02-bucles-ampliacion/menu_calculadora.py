# Autor: JAPR
# Fecha: 03/12/2026
# Escribe una calculadora con menú que se repite hasta elegir "salir". Opciones: sumar, restar,
# multiplicar, dividir, potencia y ver el historial. Guarda cada operación en una lista y avisa al
# dividir entre cero. Usa try/except para que no se cierre si se escribe un número mal.

# Declaramos el historial de operaciones
historial = []

# Repetimos el menú hasta que el usuario quiera salir
while True:
    print("\n1) Sumar  2) Restar  3) Multiplicar  4) Dividir  5) Potencia  6) Historial  0) Salir")
    opcion = input("Opción: ").strip()

    if opcion == "0":
        print("¡Hasta luego!")
        break
    if opcion == "6":
        # enumerate da la posición y el elemento a la vez; start=1 empieza a contar en 1
        for i, operacion in enumerate(historial, start=1):
            print(f"  {i}. {operacion}")
        if not historial:
            print("  (vacío)")
        continue
    if opcion not in ("1", "2", "3", "4", "5"):
        print("Opción no válida")
        continue

    # Pedimos los dos números controlando el error de conversión
    try:
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
    except ValueError:
        print("Eso no es un número")
        continue

    # Calculamos según la opción
    if opcion == "1":
        resultado, signo = a + b, "+"
    elif opcion == "2":
        resultado, signo = a - b, "-"
    elif opcion == "3":
        resultado, signo = a * b, "x"
    elif opcion == "4":
        if b == 0:
            print("No se puede dividir entre cero")
            continue
        resultado, signo = a / b, "/"
    else:
        # 0 ** -1 lanza ZeroDivisionError y 10.0 ** 400 OverflowError: sin el try, el menú y el historial se perderían
        try:
            resultado, signo = a ** b, "^"
        except (ZeroDivisionError, OverflowError) as e:
            print(f"No se puede calcular la potencia: {e}")
            continue

    texto = f"{a:g} {signo} {b:g} = {resultado:g}"
    historial.append(texto)
    print(texto)
