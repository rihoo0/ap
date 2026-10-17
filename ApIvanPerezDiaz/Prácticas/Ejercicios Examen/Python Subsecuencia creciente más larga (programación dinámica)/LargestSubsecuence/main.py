from solve import *

first_line = input().split()
item_count = int(first_line[0])

items = []
for i in range(1, item_count+1):
    parts = input().split()
    items.append(int(parts[0]))

value, taken = solve_tabulation(items)
print(value)
print(taken)
