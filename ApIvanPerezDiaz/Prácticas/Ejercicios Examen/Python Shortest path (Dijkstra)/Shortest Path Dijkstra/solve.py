import networkx as nx
from sys import maxsize as infinite
from simple_stack import Stack


def solve(graph, from_node, to_node):

    min_dist = infinite
    stack = Stack()

    stack.push((from_node, to_node, [from_node], 0))

    def dfs_recurs():
        nonlocal min_dist
        current_node, final_node, current_solution, current_distance = stack.pop()

        if current_node == final_node:
            if current_distance < min_dist:
                min_dist = current_distance
            return

        for vecino in graph.neighbors(current_node):
            if vecino not in current_solution:
                dist = graph.edges[(current_node, vecino)]["weight"]
                stack.push((vecino, final_node, current_solution + [vecino], current_distance + dist))
                dfs_recurs()

    dfs_recurs()
    return min_dist   # En caso de que no exista el camino

