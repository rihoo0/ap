from node import *

def solve_branch_and_bound_LDS(capacity, items, record_visiting_order = False):
    """"
    :param capacity: capacidad de la mochila
    :param items: items de la mochila
    :param record_visiting_order: activa/desactiva el registro de nodos visitados
    :return: best_value, taken, visiting_order
    """
    alive = []
    visiting_order = []
    # ...
    raiz = Node(0, [], 0, 0)
    alive.append(raiz)
    
    
    while len(alive) > 0:
        current = alive.pop()
        if record_visiting_order:
            visiting_order.append(current.index)
        # ...
        #PURGA
        if current.room < 0:
            continue
        

        
        #BRANCH
        
        
        
        

    return 0, [], visiting_order