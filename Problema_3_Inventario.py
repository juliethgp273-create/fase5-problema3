"""Fase 5: cálculo de cantidades para reabastecer el inventario."""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades que faltan para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Cada fila contiene código, artículo, stock actual y stock mínimo.
    inventario = [
        ["A001", "Harina de maíz (kg)", 4, 10],
        ["A002", "Aceite (L)", 8, 8],
        ["A003", "Pollo (kg)", 12, 9],
        ["A004", "Huevos (unidades)", 0, 30],
        ["A005", "Carne (kg)", 3, 7],
    ]

    print("INFORME DE REABASTECIMIENTO")
    print(f"{'Artículo':<25} {'Cantidad a pedir':>16}")
    for codigo, nombre, stock_actual, stock_minimo in inventario:
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<25} {cantidad:>16}")


if __name__ == "__main__":
    main()
