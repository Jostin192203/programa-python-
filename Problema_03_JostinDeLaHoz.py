# Fase 5 - Evaluación Final POA - Problema 3: Reabastecimiento de inventario
# Autor: Jostin José De La Hoz Ventura

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def main():
    # Matriz: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A001", "Tornillos", 50, 100],
        ["A002", "Tuercas", 120, 80],
        ["A003", "Arandelas", 30, 30],
        ["A004", "Clavos", 10, 75],
        ["A005", "Pernos", 0, 40],
    ]

    total = 0
    print("INFORME DE REABASTECIMIENTO")
    print("-" * 35)
    print(f"{'Artículo':<20}{'Cantidad a pedir':>15}")
    print("-" * 35)

    for fila in inventario:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        total = total + cantidad
        print(f"{nombre:<20}{cantidad:>15}")

    print("-" * 35)
    print(f"{'Total de unidades':<20}{total:>15}")


main()