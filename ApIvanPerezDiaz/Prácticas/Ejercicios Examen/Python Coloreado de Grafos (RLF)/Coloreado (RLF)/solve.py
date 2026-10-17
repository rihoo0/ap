import networkx as nx


def rlf_graph_coloring(graph):
    nodes = set(graph.nodes())
    colors = {}  # Dicciónario key= nodo, value= color
    color = 0  # Empezamos por el color 0

    # Escribir el código a partir de aquí
    # _________________________________________________________________________

    while nodes:
        max_node = None
        max_degree = -1

        for node in nodes:
            if graph.degree(node) > max_degree:
                max_degree = graph.degree(node)
                max_node = node

        colors[max_node] = color
        same_colors_set = set()
        same_colors_set.add(max_node)

        available_nodes = nodes - same_colors_set
        for node in available_nodes:
            if not any(neighbor in same_colors_set for neighbor in graph.neighbors(node)):
                same_colors_set.add(node)
                colors[node] = color

        nodes -= same_colors_set
        color += 1

    # _________________________________________________________________________

    # Ordenamos el diccionario de colores por número de nodo
    sorted_dict = {k: colors[k] for k in sorted(colors)}

    # Devolvemos los valores del diccionario ordenado en una lista
    return list(sorted_dict.values())
