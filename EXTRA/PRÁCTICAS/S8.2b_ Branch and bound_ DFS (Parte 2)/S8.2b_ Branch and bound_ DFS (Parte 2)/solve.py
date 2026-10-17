from node import *

def solve_branch_and_bound_DFS(capacity, items, record_visiting_order = False):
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
    maximo = 0
    escoger = []
    # 1) Creamos el nodo raiz.
    # ...
    raiz = Node(0, [], 0, capacity)
    # Lo añadimos a la lista de nodos vivos (alive)
    # ...
    alive.append(raiz)
    # Mientras haya nodos en la lista de nodos vivos
    # ...
    while len(alive) > 0:
        # Avanzamos al siguiente nodo de nuestro recorrido DFS (hacemos un pop
        # de la lista) y lo registramos en nuestro recorrido DFS.

        current = alive.pop()
        if record_visiting_order:
            visiting_order.append(current.index)
        # Condiciones de poda
        # ...
        if current.value == current.estimate(items) and current.value > maximo and current.room > 0:
            maximo = current.value
            escoger = current.taken
            
        if current.room < 0 or maximo > current.estimate(items):
            continue

        # Si no hemos llegado al final del árbol
        #    1) Ramificamos (branch) por la derecha (append)
        #    2) Ramificamos (branch) por la izquierda (append)
        # ...
        if current.index < len(items):
            alive.append(Node(current.index + 1, current.taken.copy(), current.value, current.room))
            almacen = current.taken.copy()
            almacen.append(current.index + 1)
            alive.append(Node(current.index + 1, almacen.copy(), current.value + items[current.index][1], current.room -items[current.index][2]))
            
    return maximo, escoger, visiting_order