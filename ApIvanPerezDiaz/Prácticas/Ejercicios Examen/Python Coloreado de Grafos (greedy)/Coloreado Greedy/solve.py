def greedy_coloring(graph, order_nodes):

    node_colors = [-1] * len(order_nodes)

    for node in order_nodes:
        node_index = order_nodes.index(node)
        used_colors = set()

        for neighbor in graph.neighbors(node):
            neighbor_index = order_nodes.index(neighbor)
            if node_colors[neighbor_index] != -1:
                used_colors.add(node_colors[neighbor_index])

        color = 0
        while color in used_colors:
            color += 1
        node_colors[node_index] = color

    return node_colors
