# ----------------------------------------------------
# NO MODIFIQUES ESTE FICHERO PARA QUE SE PUEDA EVALUAR
# CORRECTAMENTE TU CÓDIGO
# ----------------------------------------------------

import networkx as nx
from solve import *

input_source = open("test.txt", 'r', newline = '')

first_line = input_source.readline().split()
num_nodes  = int(first_line[0])
num_edges  = int(first_line[1])

graph = nx.Graph()
graph.add_nodes_from(range(1,num_nodes+1))
for j in range(1, num_edges+1):
    parts = input_source.readline().split()
    graph.add_edge(int(parts[0]), int(parts[1]))

solution = solve(graph)

# VPL output

for sublist in solution:
    sublist.sort()
solution.sort()
solution.sort(key=len)
print(solution)
