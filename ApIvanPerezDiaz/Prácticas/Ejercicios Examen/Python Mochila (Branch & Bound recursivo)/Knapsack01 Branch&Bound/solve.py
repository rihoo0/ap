from node import *


def solve_branch_and_bound_DFS(capacity, items, record_visiting_order=False):
    """"
    :param capacity: capacidad de la mochila
    :param items: items de la mochila
    :param record_visiting_order: activa/desactiva el registro de nodos visitados
    :return: best_value, taken, visiting_order
    """

    visiting_order = []

    root_node = Node(index=0, taken=[], value=0, room=capacity)
    best_value = 0
    best_taken = []
    alive = []

    alive.append(root_node)

    while len(alive) != 0:
        current = alive.pop()

        if record_visiting_order:
            visiting_order.append(current.index)

        if current.room >= 0:
            valor_estimado = current.estimate(items)
            if valor_estimado > best_value:
                if current.value > best_value:
                    best_value = current.value
                    best_taken = current.taken.copy()

        if current.index < len(items):
            item = items[current.index]

            if current.room >= item.weight:
                taken = current.taken.copy()
                taken.append(current.index)
                n_izquierdo = Node(current.index + 1, taken, current.value + item.value, current.room - item.weight)
                alive.append(n_izquierdo)

            n_derecho = Node(current.index + 1, current.taken.copy(), current.value, current.room)
            alive.append(n_derecho)

    for i in range(len(best_taken)):
        best_taken[i] = best_taken[i] + 1

    return best_value, best_taken, visiting_order