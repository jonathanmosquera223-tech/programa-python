# Fase 5 - Evaluación Final POA

**Curso:** Fundamentos de Programación (213022) - UNAD
**Estudiante:** Jonathan Stven Mosquera

## Problema 3: Reabastecimiento de inventario

El programa trabaja con una matriz de inventario donde cada fila tiene el formato:

`[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]`

Con una función se calcula la cantidad exacta que hay que pedir de cada artículo:

- Si el stock actual es **menor** que el stock mínimo, se pide `stock mínimo - stock actual`.
- Si el stock actual es **mayor o igual** al mínimo, se pide **0**.

Al final se muestra un informe con el nombre de cada artículo, la cantidad a solicitar, el número de artículos que necesitan reabastecerse y el total de unidades a pedir.

## Cómo ejecutarlo

Se necesita tener Python 3 instalado. Desde la carpeta del proyecto:

```
python Fase5_Problema3_JonathanMosquera.py
```

## Resultado esperado

| Artículo | Stock | Mínimo | Cantidad a pedir |
|---|---|---|---|
| Cuadernos | 25 | 40 | 15 |
| Lapiceros | 120 | 100 | 0 |
| Borradores | 15 | 30 | 15 |
| Resaltadores | 50 | 50 | 0 |
| Carpetas | 8 | 20 | 12 |
| Tijeras | 12 | 10 | 0 |

**Artículos a reabastecer:** 3 · **Total de unidades a pedir:** 42
