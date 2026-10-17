import networkx as nx
import matplotlib.pyplot as plt

from graph_utils import *
from solve import *

graph = build_digraph_with_weights('prueba.txt')

if not nx.is_directed_acyclic_graph(graph):
    print("El grafo contiene ciclos")
    cycles = list(nx.simple_cycles(graph))
    print("Ciclos encontrados: ", cycles)
else:
    print("El grafo es un DAG (Grafo Dirigido Acíclico)")

pos = nx.circular_layout(graph)
nx.draw(graph, pos, node_color='lightgreen', with_labels=True)
edge_labels = nx.get_edge_attributes(graph, 'weight')
nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)

plt.show()

assert nx.is_directed_acyclic_graph(graph)   # Our input graphs must be ok

solution = dfs_topological_sort(graph)
d_swap = {v: k for k, v in solution.items()}

print(dict(sorted(d_swap.items())))