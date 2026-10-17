from solve import *

file_name = "test.txt"
input_source = open(file_name, 'r', newline = '')

first_line = input_source.readline().split()
numValues  = int(first_line[0])

items = []
for j in range(1, numValues+1):
    parts      = input_source.readline().strip()
    items.append (int(parts[0]))

solve(items)
print(items)