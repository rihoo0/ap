from solve import *

first_line = input().split()
numValues  = int(first_line[0])

items = []
for j in range(1, numValues+1):
    parts      = input().split()
    items.append (int(parts[0]))

median_index = len(items) // 2
median_value = solve(items, median_index)

print(median_value)