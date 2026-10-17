import networkx as nx
from simple_queue import *

def bfs_path(graph, first_node, last_node):
    """
    Compute the shortest path from the first_node to the last_node
    of the non-directed graph G. Return a list with the nodes.
    """
    memoria = {}

    route = []
    visible_nodes = set()
    cola = Queue()

    visible_nodes.add(first_node)
    cola.enqueue(first_node)
    memoria[first_node] = None

    while not cola.isEmpty():
        current_node = cola.dequeue()
        if current_node == last_node:
            break

        for vecino in graph.neighbors(current_node):
            if vecino not in visible_nodes:
                visible_nodes.add(vecino)
                cola.enqueue(vecino)
                memoria[vecino] = current_node

    if last_node in memoria:
        current_node = last_node
        while current_node is not None:
            route.append(current_node)
            current_node = memoria[current_node]

    return route[::-1]
