import networkx as nx


def solve(input_list, voltage):
    solutions_list = []

    # Crear un grafo dirigido
    graph = nx.DiGraph()
    for edge in input_list:
        start, final = edge.split()
        graph.add_edge(int(start), int(final))

    min_distance = float("inf")  # Inicializar la distancia mínima

    def search(current_node, current_solution, distance):
        nonlocal min_distance

        # Verificamos si hemos alcanzado el voltaje deseado
        if current_node == voltage:
            # Actualizar la solución si la distancia es menor que la mínima
            if distance < min_distance:
                min_distance = distance
                solutions_list.clear()  # Limpiar soluciones anteriores
                solutions_list.append(current_solution.copy())
            elif distance == min_distance:
                solutions_list.append(current_solution.copy())
            return

        # Podar ramas si la distancia actual ya supera la mínima
        if distance >= min_distance:
            return

        # Recorrer los vecinos
        for vecino in graph.neighbors(current_node):
            if vecino not in current_solution:  # Evitar ciclos
                new_current_solution = current_solution.copy()
                new_current_solution.append((current_node, vecino))
                new_distance = distance + 1
                search(vecino, new_current_solution, new_distance)  # Llamada recursiva

    # Comenzar la búsqueda desde el nodo 0
    if 0 in graph.nodes:
        search(0, [], 0)

    return solutions_list