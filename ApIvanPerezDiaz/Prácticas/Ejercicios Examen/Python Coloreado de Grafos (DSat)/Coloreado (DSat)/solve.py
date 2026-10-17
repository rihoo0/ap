import networkx as nx


def dsat_coloring(graph, order_nodes):
    # Implementación del algoritmo DSatur
    nodes_colors = {}
    for node in order_nodes:
        nodes_colors[node] = None

    # Escribir el código a partir de aquí
    # _____________________________________________________________________

    # 1.Tener los nodos con sus respectivos grados
    node_degrees = {}

    for node in order_nodes:
        degree = graph.degree(node)
        node_degrees[node] = degree

    # Seleccionar el primer nodo por su grado (el mayor)
    max_degree = -1
    start_node = None

    for node, degree in node_degrees.items():
        if degree > max_degree:
            max_degree = degree
            start_node = node

    # Asignar color al nodo elegido
    min_color = 0

    if start_node is not None:
        nodes_colors[start_node] = min_color    # Asignamos primer color

    # Colorear siguentes nodos (funcion para grado saturacion)
    def saturation(node):
        used_colors = set()
        for neighbor in graph.neighbors(node):
            if nodes_colors[neighbor] is not None:
                used_colors.add(nodes_colors[neighbor])
        return len(used_colors)

    # Continuacion Dsat
    while None in nodes_colors.values():

        uncolored_nodes = []

        for node in order_nodes:
            if nodes_colors[node] == None:
                uncolored_nodes.append(node)

        current_sat = -1
        selected_node = None

        for node in uncolored_nodes:
            if saturation(node) > current_sat:
                current_sat = saturation(node)
                selected_node = node

            elif saturation(node) == current_sat:   # Orden lexicográfico
                if node_degrees[node] > node_degrees[selected_node]:
                    selected_node = node

        colores = set()
        for vecino in graph.neighbors(selected_node):
            if nodes_colors[vecino] is not None:
                colores.add(nodes_colors[vecino])

        color = 0
        while color in colores:
            color += 1
        nodes_colors[selected_node] = color

    # _____________________________________________________________________

    return [nodes_colors[node] for node in order_nodes]
