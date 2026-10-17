# main.py
import networkx as nx
from graph_utils import build_graph
from solve import bfs_path_length

def main():
    graph = build_graph('prueba.txt')

    print(f'Nodos: {list(graph.nodes())}')
    print(f'Aristas: {list(graph.edges())}')
    first_node = 0
    distances = bfs_path_length(graph, first_node)

    ordered_distances = dict(sorted(distances.items()))
    print(f'Distacias: {ordered_distances}')

if __name__ == "__main__":
    main()

