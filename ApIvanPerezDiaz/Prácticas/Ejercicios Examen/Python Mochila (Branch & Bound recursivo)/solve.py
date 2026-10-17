from node import *

def solve_branch_and_bound_DFS(capacity, items, record_visiting_order = False):
    """"
    :param capacity: capacidad de la mochila
    :param items: items de la mochila
    :param record_visiting_order: activa/desactiva el registro de nodos visitados
    :return: best_value, taken, visiting_order
    """

    visiting_order = []

    root_node  = Node(index = 0, taken = [], value = 0, room = capacity)
    best       = root_node
    best_value = 0
    
    # ...

    return 0, [], visiting_order