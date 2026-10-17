import networkx as nx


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

    Numero_nodos = graph.number_of_nodes()

    visibleNodes = set()  # En este ejercicio utilizamos un set
                          # para recordar los nodos visibles
    order = {}          # Diccionario para guardar el nodo con su posición

    def dfs(u):
        nonlocal Numero_nodos  # Ponemos el nonlocal para que python no cree nuevas N.
        visibleNodes.add(u)
        for vecino in graph.neighbors(u):
            if vecino not in visibleNodes:
                dfs(vecino)
        order[u] = Numero_nodos     # Se guarda el nodo con la posición
        Numero_nodos -= 1

        return

    for nodo in range(1, Numero_nodos + 1): # Si el grafo tiene nodo 0 se pone solo Numero_nodos
        if nodo not in visibleNodes:
            dfs(nodo)

    return order