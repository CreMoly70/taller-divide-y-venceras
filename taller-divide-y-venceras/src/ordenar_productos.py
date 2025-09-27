import csv
import argparse
from merge_sort import merge_sort

def leer_csv(path):
    productos = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            productos.append({
                'id': int(row['id']),
                'nombre': row['nombre'],
                'precio': float(row['precio']),
                'calificacion': int(row['calificacion']),
                'stock': int(row.get('stock', 0))
            })
    return productos

def cmp_producto(a, b):
    if a['calificacion'] != b['calificacion']:
        return a['calificacion'] > b['calificacion']
    return a['precio'] < b['precio']

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', default='data/productos.csv')
    parser.add_argument('--top', type=int, default=10)
    parser.add_argument('--output', default='outputs/productos_ordenados.csv')
    args = parser.parse_args()

    productos = leer_csv(args.input)
    ordenados = merge_sort(productos, cmp_producto)

    # Guardar CSV ordenado
    with open(args.output, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['id','nombre','precio','calificacion','stock'])
        writer.writeheader()
        writer.writerows(ordenados)

    # Mostrar top productos
    for p in ordenados[:args.top]:
        print(p)
