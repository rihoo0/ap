import networkx as nx


def solve(tuneles_entrada):
    solutions_list = []
    tuneles = []

    for tunel in tuneles_entrada:
        cueva1, cueva2 = tunel.split("-")
        tuneles.append((cueva1, cueva2))

    graph = nx.Graph()

    for cueva1, cueva2 in tuneles:
        graph.add_edge(cueva1, cueva2)

    # DFS recursivo para encontrar todas las rutas válidas
    def dfs(current_node, current_solution):
        if current_node == 'end':
            solutions_list.append(current_solution.copy())
            return

        for vecino in graph.neighbors(current_node):
            if vecino.isupper() or vecino not in current_solution:  # Cueva grande o no visitada
                new_current_solution = current_solution.copy()
                new_current_solution += [vecino]
                dfs(vecino, new_current_solution)

    dfs("start", ["start"])

    return len(solutions_list), solutions_list
