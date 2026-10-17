# graph_utils.py
import networkx as nx

def build_graph(file_path):
    # Leer el archivo con los datos del grafo
    with open(file_path, 'r') as file:
        lines = file.readlines()

    first_line = lines[0].split()
    num_nodes = int(first_line[0])
    num_edges = int(first_line[1])

    graph = nx.Graph()

    for i in range(num_nodes):
        graph.add_node(i)

    for line in lines[1: num_edges + 1]:
        edge = line.split()
        u, v = map(int, edge)
        graph.add_edge(u, v)

    return graph
