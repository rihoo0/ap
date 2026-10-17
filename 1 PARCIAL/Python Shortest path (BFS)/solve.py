from queue import Queue

import networkx   as nx
from simple_queue import *

def bfs_path(graph, first_node, last_node):
    """
    Compute the shortest path from the first_node to the last_node
    of the non-directed graph G. Return a list with the nodes.
    """

    visited_nodes = []
    queue = Queue()
    visited_nodes.append(first_node)
    queue.enqueue(first_node)

    def bfs(first_node, last_node):
        while not queue.isEmpty():
            node = queue.dequeue()
            for neighbor in graph.neighbors(node):
                if neighbor not in visited_nodes:
                    visited_nodes.append(neighbor)
                    queue.enqueue(neighbor)

    bfs(first_node, last_node)

    return route