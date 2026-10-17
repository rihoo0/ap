import networkx   as nx
from sys import maxsize as infinite
from simple_queue import *

def bfs_path_length(graph, first_node):
    """
    Compute the shortest path length of the non-directed graph G
    starting from node first_node. Return a dictionary with the
    distance (in number of steps) from first_node to all the nodes.
    """

    distancia = {}                 # Diccionario con la distancia desde
                                  # firstNode al resto de los nodos.
    for node in graph.nodes():
        distancia[node] = infinite

    q = Queue()
    visited = []

    distancia[first_node] = 0
    q.enqueue(first_node)
    visited.append(first_node)

    while not q.isEmpty():
        vertex = q.dequeue()
        for vecino in graph.neighbors(vertex):
            if vecino not in visited:
                q.enqueue(vecino)
                distancia[vecino] = distancia[vertex] + 1
                visited.append(vecino)

    return distancia
