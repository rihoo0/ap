from solve import *

print("Entrar número de valores de la lista: ")
numValues = int(input())

print("Entrar secuencialmente cada número:")

items = []
for j in range(1, numValues+1):
    parts = input().split()
    items.append(int(parts[0]))

print(f"\nItems: {items}")
solve(items)
print(f"\nResultado ordenado: {items}")
