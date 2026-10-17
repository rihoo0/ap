from solve import *


input_source = open("test.txt", 'r', newline = '')

first_line = input_source.readline().split()
num_lines  = int(first_line[0])

input_list = []
for j in range(num_lines):
    input_list.append(input_source.readline().strip())

tree_edges_list = solve(input_list)

# VPL output
total_weight = 0
for edge in tree_edges_list:
    print(edge)
    total_weight += edge[2]['weight']

print("total weight=", total_weight)
