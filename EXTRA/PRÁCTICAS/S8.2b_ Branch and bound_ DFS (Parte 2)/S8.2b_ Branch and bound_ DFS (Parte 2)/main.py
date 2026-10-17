from collections import namedtuple

file_name = "test.txt"
input_source = open(file_name, 'r', newline = '')

from node import *
from solve import *

first_line = input_source.readline().split()
item_count = int(first_line[0])
capacity = int(first_line[1])
    
items = []
for i in range(1, item_count+1):
    line = input_source.readline()
    parts = line.split()
    items.append(Item(i, int(parts[0]), int(parts[1])))

value, taken, visiting_order = solve_branch_and_bound_DFS(capacity, items, True)

print(visiting_order)
print(value)
print(taken)
