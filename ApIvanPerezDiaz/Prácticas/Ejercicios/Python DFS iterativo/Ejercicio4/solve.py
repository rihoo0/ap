import networkx as nx

import simple_stack


def dfs_topological_sort(graph):
    """
    Compute one topological sort of the given graph.
    """

    # La solucion que retorna esta función es un diccionario de Python.
    #   * La clave del diccionario es el número del nodo
    #   * El valor es el orden topologico asignado a ese nodo
    #
    # Por ejemplo, si tenemos el siguiente grafo dirigido con 3 vertices:
    #                    3 ---> 2 ---> 1
    # ... el orden topologico es:
    #                El vértice 3 va en la primera posición
    #                El vértice 2 en la segunda posición
    #                El vértice 1 en la tercera posición
    # Con lo que debemos devolver un diccionario con este contenido:
    #     {1: 3, 2: 2, 3: 1}

    N = graph.number_of_nodes()

    visibleNodes = set()  # En este ejercicio utilizamos un set
    # para recordar los nodos visibles
    order = {}
    pila = simple_stack.Stack()

    # solve it here! ------------------------------------------------

    def dfs_iterative(u):
        nonlocal N                      # Numero de nodos

        for vecino in graph.neighbors(u):       # Se obtienen los vecinos
            if vecino not in visibleNodes:      # Se comprueba si es la primera vez que se ven
                pila.push(vecino)               # Se agrega el vecino a la pila
                visibleNodes.add(vecino)        # Se agrega el vecino a los vistos
                return                          # Acaba con el nodo en cuestión


        # Si no ya se han visitado todos los vecinos
        pila.pop()                              # Se saca el último valor de la pila
        order[u] = N                            # Se añade al set con su orden
        N -= 1                                  # Se resta la cantidad de nodos totales
        return


    for i in range(1, N + 1):
        if i not in visibleNodes:               # Si el nodo no está en visibles
            visibleNodes.add(i)                 # Se mete el nuevo nodo en visibles
            pila.push(i)                        # Se mete el nuevo nodo en la pila
            while not pila.isEmpty():           # Mientras la pila no esté vacía
                dfs_iterative(pila.peek())      # Se envía el primero de la pila cómo u a dfs
    return order


