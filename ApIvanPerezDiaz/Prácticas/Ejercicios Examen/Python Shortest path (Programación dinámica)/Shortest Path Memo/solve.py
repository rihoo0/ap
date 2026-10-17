def solve(graph, from_node, to_node):
    mem = {}
    prev = {}

    def memo(node):

        if node in mem:
            return mem[node]

        if node == to_node:
            return 0

        dist_min = float("inf")

        for vecino in graph.neighbors(node):
            current_dist = memo(vecino) + graph.edges[(node, vecino)]["weight"]

            if current_dist < dist_min:
                dist_min = current_dist
                prev[vecino] = node

        mem[node] = dist_min
        return dist_min

    def remake():
        path = []
        current = to_node
        while current != from_node:
            path.append(current)
            current = prev[current]
        path.append(from_node)
        return path

    shortest_length = memo(from_node)
    camino = remake()

    return shortest_length, camino[::-1]
