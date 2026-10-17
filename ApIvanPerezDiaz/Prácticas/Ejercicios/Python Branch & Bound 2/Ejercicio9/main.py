from collections import namedtuple

from node import *
from solve import *
print("\nCantidad objetos :: Peso máximo")
first_line = input().split()
item_count = int(first_line[0])
capacity = int(first_line[1])

print("Valor_item :: Peso_item")
items = []
for i in range(1, item_count + 1):
    line = input()
    parts = line.split()
    items.append(Item(i, int(parts[0]), int(parts[1])))

value, taken, visiting_order = solve_branch_and_bound_DFS(capacity, items, True)

print(f"Orden de visita: {visiting_order}")
print(f"Valor: {value}")
print(f"Items elegidos: {taken}")