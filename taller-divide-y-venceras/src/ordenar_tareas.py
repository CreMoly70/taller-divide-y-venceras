from merge_sort import merge_sort

def cmp_tarea(a, b):
    if a['prioridad'] != b['prioridad']:
        return a['prioridad'] < b['prioridad']  # menor número = mayor prioridad
    return a['tiempo'] < b['tiempo']

if __name__ == '__main__':
    tareas = [
        {'nombre':'A','prioridad':2,'tiempo':5},
        {'nombre':'B','prioridad':1,'tiempo':10},
        {'nombre':'C','prioridad':1,'tiempo':2},
    ]
    ordenadas = merge_sort(tareas, cmp_tarea)
    print(ordenadas)
