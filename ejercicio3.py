from pyDatalog import pyDatalog

pyDatalog.clear()

# se crean los terminos
pyDatalog.create_terms('product, Id, Name, Price, Sales, Stock')
pyDatalog.create_terms('in_stock, product_sold, best_seller')
pyDatalog.create_terms('Id2, Name2, Price2, Sales2, Stock2')

# datos de los productos
# Formato: product(id, name, price, sales, stock)
products_data = [
    (1, 'Aztlán - Zoé', 450, 180, 8),
    (2, 'Únicos - Siddhartha', 520, 95, 5),
    (3, 'Canción Animal - Soda Stereo', 680, 250, 0),      #agotado
    (4, 'Imperfecto Extraño - Enjambre', 490, 140, 6),
    (5, 'Entropía - Humbe', 460, 175, 10),
    (6, 'Paris Texas - Kevin Kaarl', 720, 210, 0),       #agotado
    (7, '00:00 - Siddhartha', 550, 290, 6),
    (8, 'Submarine - The Marías', 510, 110, 3),
    (9, 'ULTRASODADE - Kevin Kaarl', 450, 240, 0),    #agotado
    (10, 'MEMORIA FUTURO - Siddhartha', 650, 280, 5),
]

# se agregan productos como hechos
for id, name, price, sales, stock in products_data:
    +product(id, name, price, sales, stock)

#reglas
# regla 1: Un producto está en existencia si su stock es mayor a 0
in_stock(Id, Name, Price, Sales, Stock) <= (
    product(Id, Name, Price, Sales, Stock) & 
    (Stock > 0)
)

#regla 2: Productos vendidos (ordenados por cantidad de ventas)
product_sold(Id, Name, Sales, Stock) <= (
    in_stock(Id, Name, Price, Sales, Stock)
)

# regla 3: Productos más vendidos (con ventas >= 100)
best_seller(Id, Name, Sales) <= (
    in_stock(Id, Name, Price, Sales, Stock) &
    (Sales >= 100)
)

#consultas y resultados
print("- Tienda de viinilos - SISTEMA DE INVENTARIO DE DISCOS  -")
# 1.en existencia
print("\n Vinilos disponibles en tienda (Stock > 0):")
existencias = in_stock(Id, Name, Price, Sales, Stock)
if existencias:
    print(f"{'ID':<5} {'Album - Artist':<35} {'Price':<10} {'Sales':<10} {'Stock':<10}")
    print("-" * 70)
    for prod in existencias:
        print(f"{prod[0]:<5} {prod[1]:<35} ${prod[2]:<9} {prod[3]:<10} {prod[4]:<10}")
    print(f"\n Total de vinilos disponibles: {len(existencias)}")
else:
    print("No hay vinilos en existencia")
# 2. más vendidos
print("\n Vinilos más vendidos (Ventas >= 100):")
print("-" * 70)
vendidos = best_seller(Id, Name, Sales)
if vendidos:
    # Sort by sales (descending)
    vendidos_ordenados = sorted(vendidos, key=lambda x: x[2], reverse=True)
    print(f"{'#':<5} {'Album - Artist':<40} {'Sales':<10}")
    print("-" * 70)
    for i, prod in enumerate(vendidos_ordenados, 1):
        print(f"{i:<5} {prod[1]:<40} {prod[2]:<10}")
    print(f"\n Total de vinilos más vendidos: {len(vendidos_ordenados)}")
else:
    print("No hay vinilos con ventas >= 100")
# 3. sin stock (informativo)
print("\n Vinilos agotados:")
print("-" * 70)
sin_stock = []
for id, name, price, sales, stock in products_data:
    if stock <= 0:
        sin_stock.append((id, name, sales))
if sin_stock:
    print(f"{'ID':<5} {'Album - Artist':<40} {'Total Sales':<15}")
    print("-" * 70)
    for prod in sin_stock:
        print(f"{prod[0]:<5} {prod[1]:<40} {prod[2]:<15}")
    print(f"\n Se agotaron {len(sin_stock)} títulos ")
else:
    print("Todos los vinilos están disponibles")
# 4. estadisticas generales
print("\n estadisticas de la tienda:")
print("-" * 70)
total_productos = len(products_data)
productos_disponibles = len(existencias) if existencias else 0
productos_agotados = len(sin_stock)
print(f" Total de títulos en catálogo: {total_productos}")
print(f" Vinilos disponibles: {productos_disponibles}")
print(f" Vinilos agotados: {productos_agotados}")
# Calcular ventas totales de productos disponibles
if existencias:
    ventas_totales = sum(prod[3] for prod in existencias)
    valor_inventario = sum(prod[2] * prod[4] for prod in existencias)
    print(f" Ventas totales (vinilos disponibles): {ventas_totales} unidades")
    print(f" Valor del inventario actual: ${valor_inventario:,.2f} MXN")
