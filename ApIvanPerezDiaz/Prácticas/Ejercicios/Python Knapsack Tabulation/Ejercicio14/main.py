from collections import namedtuple
from solve_tabulation import *

Item = namedtuple("Item", ['index', 'value', 'weight'])

print("\nCantidad de objetos: ")
N = int(input())
print("Capacidad de la mochila: ")
capacity = int(input())

items = []
print("Valor y Peso de cada objeto (separar con espacio):")
for i in range(1, N + 1):
    parts = input().split()
    items.append(Item(i, int(parts[0]), int(parts[1])))

# Comenzamos programando la recurrencia mediante memoization
value1, taken1, table1 = solve_tabulation(items, capacity)
print(f"\nGanancia máxima: {value1}\n")
print("Lista de elegidos (1 se elige, 0 no se elige):")
print(taken1)
print("\nTabla de ejecución tabulation:")
print(table1)