# -*- coding: utf-8 -*-
# ---------------------------------------------------------------
# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022) - UNAD
# Estudiante: Jonathan Stven Mosquera
# Problema 3: ¿Qué artículos del inventario hay que reabastecer?
# ---------------------------------------------------------------

# Matriz de inventario. Cada fila es un artículo con este orden:
# [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Cuadernos",    25,  40],
    ["A002", "Lapiceros",   120, 100],
    ["A003", "Borradores",   15,  30],
    ["A004", "Resaltadores", 50,  50],
    ["A005", "Carpetas",      8,  20],
    ["A006", "Tijeras",      12,  10],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve cuántas unidades hay que pedir de un artículo.

    Si lo que hay en bodega no alcanza el mínimo, se pide justo
    lo que falta para llegar a él. Si ya se cumple el mínimo,
    no se pide nada (cero).
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_informe(matriz):
    """Recorre la matriz e imprime el nombre de cada artículo
    junto con la cantidad exacta que se debe solicitar."""
    print("=" * 52)
    print("     INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 52)
    print(f"{'Artículo':<15}{'Stock':>8}{'Mínimo':>9}{'Cantidad a pedir':>20}")
    print("-" * 52)

    total_unidades = 0
    articulos_a_pedir = 0

    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{nombre:<15}{stock_actual:>8}{stock_minimo:>9}{cantidad:>20}")

        total_unidades = total_unidades + cantidad
        if cantidad > 0:
            articulos_a_pedir = articulos_a_pedir + 1

    print("-" * 52)
    print(f"Artículos que necesitan reabastecerse: {articulos_a_pedir}")
    print(f"Total de unidades a solicitar: {total_unidades}")
    print("=" * 52)


# Programa principal
mostrar_informe(inventario)
