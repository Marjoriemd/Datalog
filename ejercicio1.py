from pyDatalog import pyDatalog

#1 se crean los términos
pyDatalog.create_terms('padre, madre, progenitor, hijo, hermano, abuelo, nieto, X, Y, P, A, N, H')

# Hechos
+padre('juan', 'maria')
+padre('juan', 'carlos')
+madre('ana', 'maria')
+madre('ana', 'carlos')
+padre('maria', 'jose')
+madre('maria', 'jose')

# 2. Reglas de Datalog
hermano(X, Y) <= (padre(P, X) & padre(P, Y) & (X != Y))
abuelo(A, N) <= (padre(A, P) & padre(P, N))

# Relación inversa: Hijo es el argumento 2 de padre/madre
hijo(P, H) <= padre(P, H)
hijo(P, H) <= madre(P, H)

# Relación inversa: Nieto es el argumento 2 de abuelo
nieto(N, A) <= abuelo(A, N)


# 1. Consulta Hermanos
print("\n--- Relación Hermanos ---")
print("Hermanos:", hermano(X, Y))
print("-------------------------\n")

# 2. Consulta Abuelos
print("--- Relación Abuelos ---")
print("Abuelos:", abuelo(A, N))
print("------------------------\n")

# 3. Consulta Hijos de Juan
print("--- Hijos de Juan ---")
print("Hijos:", hijo('juan', X))
print("---------------------------------------\n")

# 4. Consulta Hermanos de María
print("--- Hermanos de Maria ---")
print("Hermanos:", hermano('maria', Y))
print("-------------------------\n")

# 5. Consulta Nietos de Juan
print("--- Nietos de Juan---")
print("Nietos:", nieto(N, 'juan'))
print("------------------------------------------------------\n")