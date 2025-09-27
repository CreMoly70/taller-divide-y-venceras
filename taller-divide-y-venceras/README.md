# Taller Divide y Vencerás

Este proyecto implementa el algoritmo **Merge Sort** para ordenar:

1. **Tareas** por prioridad y tiempo.
2. **Productos** desde un CSV por calificación (descendente) y precio (ascendente).

## Estructura

```
taller-divide-y-venceras/
├─ data/                # archivo productos.csv
├─ src/
│  ├─ merge_sort.py     # implementación genérica de Merge Sort
│  ├─ ordenar_productos.py
│  └─ ordenar_tareas.py
├─ outputs/             # CSV ordenado se genera aquí
├─ tests/
│  └─ test_merge_sort.py
├─ requirements.txt
└─ README.md
```

## Requisitos

- Python 3.8+
- pip

Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Uso

Ordenar productos:
```bash
python src/ordenar_productos.py --input data/productos.csv --top 10 --output outputs/productos_ordenados.csv
```

Ordenar tareas (ejemplo):
```bash
python src/ordenar_tareas.py
```

## Tests

```bash
pytest -q
```
