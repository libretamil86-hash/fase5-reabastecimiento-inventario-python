# Fase 5 - Fundamentos de Programacion - Grupo 213022_623
# Problema 3: Reabastecimiento de inventario
# Los registros son datos de prueba, no inventario real ni datos de la UNAD.

# Matriz: [Codigo, Nombre, Stock actual, Stock minimo requerido]
inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 12, 8],
    ["A003", "Monitor", 3, 6],
    ["A004", "Cable HDMI", 15, 15],
    ["A005", "Memoria USB", 4, 10]
]

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula la cantidad exacta que debe solicitarse."""
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir

def mostrar_reabastecimiento(matriz_inventario):
    """Recorre la matriz y presenta el resultado de cada articulo."""
    print("\nREPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("-" * 55)
    print("{:<20} {:>25}".format("Articulo", "Cantidad a solicitar"))
    print("-" * 55)
    for articulo in matriz_inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print("{:<20} {:>25}".format(nombre, cantidad))
    print("-" * 55)

# Programa principal
mostrar_reabastecimiento(inventario)
