"""
Fase 5 - Evaluación Final POA | Fundamentos de Programación (213022) - UNAD
Problema 3: Inventario y reabastecimiento

Determina la cantidad exacta que se debe pedir de cada artículo de un inventario.

Formato de cada fila de la matriz:
    [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]

Regla de negocio:
    - Si stock_actual < stock_minimo  -> pedir (stock_minimo - stock_actual)
    - Si stock_actual >= stock_minimo -> pedir 0

Ejecución: Google Colab o cualquier Python 3.8+ (sin librerías externas).
"""

# ---------------------------------------------------------------------------
# 1. DATOS INICIALES (estructura secuencial): matriz de inventario
#    Cada fila cubre uno de los casos de prueba solicitados.
# ---------------------------------------------------------------------------
inventario = [
    # [Código, Nombre,             Stock actual, Stock mínimo]
    ["ART-001", "Cuaderno argollado", 5, 15],   # Caso 1: stock menor al mínimo
    ["ART-002", "Lapicero negro",     10, 10],  # Caso 2: stock igual al mínimo
    ["ART-003", "Resma de papel",     20, 12],  # Caso 3: stock mayor al mínimo
    ["ART-004", "Marcador borrable",   0,  8],  # Caso 4: stock en cero
    ["ART-005", "Carpeta oficio",     14, 15],  # Caso 5: por debajo por 1 unidad
]

# Posiciones de cada dato dentro de una fila (evita "números mágicos")
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


# ---------------------------------------------------------------------------
# 2. FUNCIONES (modularización)
# ---------------------------------------------------------------------------
def calcular_pedido(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir para un artículo.

    Parámetros:
        stock_actual (int): unidades disponibles en bodega.
        stock_minimo (int): unidades mínimas requeridas.

    Retorna:
        int: stock_minimo - stock_actual si hay faltante; 0 en caso contrario.
    """
    # Estructura de control (condicional)
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def procesar_inventario(matriz):
    """Recorre la matriz y calcula el pedido de cada artículo.

    Retorna:
        list: lista de filas [código, nombre, stock actual, stock mínimo, pedido].
    """
    resultados = []

    # Estructura de repetición: recorre cada fila (artículo) de la matriz
    for fila in matriz:
        codigo = fila[COL_CODIGO]
        nombre = fila[COL_NOMBRE]
        stock_actual = fila[COL_STOCK_ACTUAL]
        stock_minimo = fila[COL_STOCK_MINIMO]

        pedido = calcular_pedido(stock_actual, stock_minimo)
        resultados.append([codigo, nombre, stock_actual, stock_minimo, pedido])

    return resultados


def imprimir_reporte(resultados):
    """Muestra en consola el reporte de reabastecimiento."""
    print("=" * 66)
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 66)
    print(f"{'Código':<9}{'Artículo':<22}{'Actual':>7}{'Mínimo':>8}{'A pedir':>10}")
    print("-" * 66)

    # Estructura de repetición: imprime una línea por artículo
    for codigo, nombre, actual, minimo, pedido in resultados:
        print(f"{codigo:<9}{nombre:<22}{actual:>7}{minimo:>8}{pedido:>10}")

    print("-" * 66)
    print("\nLISTA DE PEDIDOS (nombre y cantidad exacta a solicitar):")
    for _, nombre, _, _, pedido in resultados:
        if pedido == 1:
            print(f"  - {nombre}: pedir 1 unidad")
        elif pedido > 1:
            print(f"  - {nombre}: pedir {pedido} unidades")
        else:
            print(f"  - {nombre}: no requiere pedido (0 unidades)")


def ejecutar_pruebas():
    """Pruebas automáticas de los 5 casos (normales y bordes exactos)."""
    casos = [
        # (stock actual, stock mínimo, pedido esperado)
        (5, 15, 10),   # menor al mínimo
        (10, 10, 0),   # exactamente igual (borde)
        (20, 12, 0),   # mayor al mínimo
        (0, 8, 8),     # stock en cero
        (14, 15, 1),   # por debajo por 1 unidad (borde)
    ]
    for actual, minimo, esperado in casos:
        obtenido = calcular_pedido(actual, minimo)
        assert obtenido == esperado, f"Falló ({actual}, {minimo}): {obtenido} != {esperado}"
    print("\nPRUEBAS: los 5 casos pasaron correctamente.")


# ---------------------------------------------------------------------------
# 3. PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------
def main():
    resultados = procesar_inventario(inventario)
    imprimir_reporte(resultados)
    ejecutar_pruebas()


if __name__ == "__main__":
    main()
