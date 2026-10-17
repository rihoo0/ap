import networkx as nx
from simple_stack import Stack
from sys import maxsize as infinite

def solve(graph, u, v):
    solutions_list = []
    min_weight = [infinite]

    stack = Stack()
    stack.push((u, v, [u], 0))

    def dfs_recursivo():
        if stack.isEmpty():
            return

        current_node, to_node, current_sol, current_weight = stack.pop()

        if current_node == to_node:
            if current_weight < min_weight[0]:
                min_weight[0] = current_weight
                solutions_list.clear()
                solutions_list.append(current_sol.copy())
            elif current_weight == min_weight[0]:
                solutions_list.append(current_sol.copy())
            return

        for vecino in graph.neighbors(current_node):
            if vecino not in current_sol:
                dist = graph.edges[(current_node, vecino)]['weight']
                stack.push((vecino, to_node, current_sol + [vecino], current_weight + dist))
                dfs_recursivo()

    dfs_recursivo()

    return solutions_list