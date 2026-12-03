# Autor: JAPR
# Fecha: 03/12/2026
# Escribe un programa que pida un número n y muestre todos los primos hasta n, diez por línea, y cuántos hay.
# Para saber si un número es primo, basta con probar divisores hasta su raíz cuadrada.
# Usa la cláusula else del bucle for (se ejecuta si el bucle termina sin break).

# Pedimos el límite
n = int(input("Primos hasta: "))

# Recorremos los candidatos y guardamos los primos en una lista
primos = []
for candidato in range(2, n + 1):
    for divisor in range(2, int(candidato ** 0.5) + 1):
        if candidato % divisor == 0:
            break  # Tiene un divisor: no es primo y salimos del bucle interno
    else:
        # Este else pertenece al for: solo se ejecuta si no ha habido break
        primos.append(candidato)

# Mostramos los primos de diez en diez
for i in range(0, len(primos), 10):  # El tercer argumento de range es el salto
    print(" ".join(f"{p:>4}" for p in primos[i:i + 10]))
print(f"Hay {len(primos)} primos hasta {n}")
