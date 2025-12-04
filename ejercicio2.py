from pyDatalog import pyDatalog

pyDatalog.clear()

# se crean los terminos 
pyDatalog.create_terms('num, divisor, no_primo, primo, N, D')

#lista de numeros a evaluar
numeros = [2, 3, 4, 5, 6, 7, 8, 9, 13, 14, 15, 16, 17, 20]

# Hechos
for n in numeros:
    +num(n)

# Generar solo los divisores REALES (que dividen exactamente)
# Pre-calculamos esto en Python y lo agregamos como hechos
for n in numeros:
    for d in range(2, n):
        if n % d == 0:  # Solo si d divide a n
            +divisor(n, d)

# Regla: no_primo si existe al menos un divisor
no_primo(N) <= num(N) & divisor(N, D)

# Regla: primo si es número, es mayor que 1 y NO es no_primo
primo(N) <= num(N) & (N > 1) & ~no_primo(N)

# resultados
print("\n números primos -")
primos = primo(N)
if primos:
    for resultado in primos:
        print(f"  {resultado[0]} es primo")
else:
    print("  No se encontraron números primos")

print("\n números NO primos -")
no_primos = no_primo(N)
if no_primos:
    for resultado in no_primos:
        print(f"  {resultado[0]} NO es primo")
else:
    print("  Todos los números son primos")

# Verificación individual
print("\n Verificación individual:")
for n in numeros:
    es_primo = primo(n)
    if es_primo:
        print(f"{n}: PRIMO")
    else:
        print(f"{n}: NO PRIMO")