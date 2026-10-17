from node import *

def solve_branch_and_bound_DFS(capacity, items, record_visiting_order=False):
    """"
    :param capacity: capacidad de la mochila
    :param items: items de la mochila
    :param record_visiting_order: activa/desactiva el registro de nodos visitados
    :return: Por ahora sólo devuelve la lista de nodos visitados
    """

    # Completa este código para realizar el recorrido DFS; tienes
    # indicados los sitios que debes completar con tres puntos
    # suspensivos ("...")

    # Utilizamos la lista 'alive' como nuestra pila de nodos vivos
    # (pendientes de visitar) para programar nuestro recorrido DFS.

    alive = []

    # Utilizamos la lista Visiting_Order como el registro de nodos
    # visitados (el contenido final de esta lista lo utiliza el VPL
    # para comprobar que nuestro recorrido DFS es correcto).

    visiting_order = []

    # 1) Creamos el nodo raiz
    # ...

    best_value = 0      # Variable para almacenar mejor valor
    best_taken = []     # Variable para almacenar el mejor taken

    first_node = Node(0, [], 0, capacity)

    # Lo añadimos a la lista de nodos vivos (alive)

    alive.append(first_node)

    # Mientras haya nodos en la lista de nodos vivos

    while len(alive) != 0:  # sustituir el True por la condición que considere más adecuada

        # Avanzamos al siguiente nodo de nuestro recorrido DFS (hacemos un pop
        # de la lista) y lo registramos en nuestro recorrido DFS.

        current = alive.pop()

        # Comprobamos si en el nodo actual hay espacio libre en la mochila
        # Comprobamos si la mejor estimación (bound) podría mejorar la solución incumbente
        # Si el valor obtenido en el nodo actual mejora la mejor solución hasta el momento,
        # actualizamos el valor de la mejor solución, y los ítems elegidos para obtener esa
        # solución (taken).
        # ...

        if record_visiting_order:
            visiting_order.append(current.index)

        # Si aún hay espacio en la maleta
        if current.room >= 0:

            valor_estimado = current.estimate(items)
            if valor_estimado > best_value:

                if current.value > best_value:
                    best_value = current.value
                    best_taken = current.taken.copy()

        # Si no hemos llegado al final del árbol
        #    1) Ramificamos (branch) por la izquierda (append)
        #    2) Ramificamos (branch) por la derecha (append)

        if current.index < len(items):
            item = items[current.index]

            # Si se elige el item, Branch por la izquierda
            if current.room >= item.weight:
                taken = current.taken.copy()
                taken.append(current.index)
                n_izquierdo = Node(current.index + 1, taken, current.value + item.value, current.room - item.weight)
                alive.append(n_izquierdo)

            # No se elige el item, Branch por la derecha
            n_derecho = Node(current.index + 1, current.taken.copy(), current.value, current.room)
            alive.append(n_derecho)

    return best_value, best_taken, visiting_order    # Valor total, Objetos seleccionados, Orden de visita



