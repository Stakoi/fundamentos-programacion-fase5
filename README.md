# Inventario y reabastecimiento (Problema 3) · Fase 5 – Evaluación Final POA

**Curso:** Fundamentos de Programación (213022) · Universidad Nacional Abierta y a Distancia (UNAD)
**Autor:** Santiago Alejandro Gonzalez Gutiérrez · **Lenguaje:** Python 3 (sin librerías externas)

## Descripción del problema

Una matriz almacena el inventario de una organización con el formato:

```
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
```

El programa determina la **cantidad exacta a pedir** de cada artículo:

| Condición | Cantidad a pedir |
|---|---|
| `stock_actual < stock_minimo` | `stock_minimo - stock_actual` |
| `stock_actual >= stock_minimo` | `0` |

Salida: lista con el nombre de cada artículo y la cantidad exacta a solicitar.

## Estructura del repositorio

```
.
├── README.md                          # Este archivo
├── inventario_reabastecimiento.py     # Código fuente (script)
└── inventario_reabastecimiento.ipynb  # Mismo código listo para Google Colab
```

## Conceptos aplicados

- **Estructuras secuenciales:** definición de la matriz y del flujo principal.
- **Estructura de control:** `if / else` en `calcular_pedido()`.
- **Estructura de repetición:** ciclos `for` en `procesar_inventario()` e `imprimir_reporte()`.
- **Funciones:** `calcular_pedido()`, `procesar_inventario()`, `imprimir_reporte()`, `ejecutar_pruebas()` y `main()`.

## Cómo ejecutarlo en Google Colab

1. Entra a [colab.research.google.com](https://colab.research.google.com) y elige **Archivo → Subir cuaderno**.
2. Sube `inventario_reabastecimiento.ipynb` (o crea un cuaderno nuevo y pega el contenido del `.py` en una celda).
3. Ejecuta la celda con **Ctrl + Enter**.

También funciona localmente: `python inventario_reabastecimiento.py`

## Casos de prueba incluidos

| Artículo | Actual | Mínimo | Pedir | Caso |
|---|---:|---:|---:|---|
| Cuaderno argollado | 5 | 15 | 10 | Menor al mínimo |
| Lapicero negro | 10 | 10 | 0 | Igual al mínimo (borde) |
| Resma de papel | 20 | 12 | 0 | Mayor al mínimo |
| Marcador borrable | 0 | 8 | 8 | Stock en cero |
| Carpeta oficio | 14 | 15 | 1 | Por debajo por 1 unidad (borde) |

## Ejemplo de salida

```
==================================================================
REPORTE DE REABASTECIMIENTO DE INVENTARIO
==================================================================
Código   Artículo               Actual  Mínimo   A pedir
------------------------------------------------------------------
ART-001  Cuaderno argollado          5      15        10
ART-002  Lapicero negro             10      10         0
ART-003  Resma de papel             20      12         0
ART-004  Marcador borrable           0       8         8
ART-005  Carpeta oficio             14      15         1
------------------------------------------------------------------

LISTA DE PEDIDOS (nombre y cantidad exacta a solicitar):
  - Cuaderno argollado: pedir 10 unidades
  - Lapicero negro: no requiere pedido (0 unidades)
  - Resma de papel: no requiere pedido (0 unidades)
  - Marcador borrable: pedir 8 unidades
  - Carpeta oficio: pedir 1 unidad

PRUEBAS: los 5 casos pasaron correctamente.
```
