import networkx as nx


def build_digraph_with_weights(file):
    with open(file, 'r') as f:
        lines = f.readlines()

    first_line = lines[0].split()
    num_nodes = int(first_line[0])
    num_edges = int(first_line[1])

    graph = nx.DiGraph()

    for i in range(1, num_nodes + 1):
        graph.add_node(i)

    for line in lines[1:num_edges + 1]:
        edge = line.split()
        u, v, weight = int(edge[0]), int(edge[1]), int(edge[2])
        graph.add_edge(u, v, weight=weight)

    return graph
