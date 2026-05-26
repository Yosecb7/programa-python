# Mostrar información del estudiante
print(f"Nombre del estudiante: Yoserit Correa")
print(f"Grupo: 213022B_2201")
print(f"Programa: Fundamentos de programación")
print(f"Código Fuente: 070707")

# Matriz de artículos
inventario = [
    ["A101", "Cuadernos", 15, 20],
    ["A102", "Lapices", 30, 25],
    ["A103", "Borradores", 8, 15],
    ["A104", "Marcadores", 12, 12],
    ["A105", "Colores", 5, 10]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar resultados
print("\n--- LISTA DE PEDIDOS ---")

for articulo in inventario:
    
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"Artículo: {nombre}")
    print(f"Cantidad a pedir: {cantidad_pedir}")
    print("---------------------------")
    