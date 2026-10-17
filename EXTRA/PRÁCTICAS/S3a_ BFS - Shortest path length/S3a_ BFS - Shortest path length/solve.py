import networkx   as nx
from sys          import maxsize as infinite
from simple_queue import *

def bfs_path_length(graph, first_node):
    """
    Compute the shortest path length of the non-directed graph G
    starting from node first_node. Return a dictionary with the
    distance (in number of steps) from first_node to all the nodes.
    """

    distance = {}                 # Diccionario con la distancia desde 
                                  # firstNode al resto de los nodos.
    for node in graph.nodes():
        distance[node] = infinite

    # solve it here!
    # ...
    #Creamos una cola y un almacen de nodos visibles
    cola = Queue()
    visibles = []
    visibles.append(first_node)
    cola.enqueue(first_node)
    distance[first_node] = 0
    
    while cola.size() > 0:
        #Tenemos el nodo actual, ahora miramos por sus vecinos
        current = cola.dequeue()
        for vecino in graph.neighbors(current):
            if vecino in visibles:
                continue
            visibles.append(vecino)
            cola.enqueue(vecino)
            distance[vecino] = distance[current] + 1

    return distance