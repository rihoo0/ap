from collections import namedtuple
from solve_memoization import *

Item = namedtuple("Item", ['index', 'value', 'weight'])

print("\nCantidad de objetos: ")
N = int(input())
print("Capacidad de la mochila: ")
capacity = float(input())

items = []
print("Valor y Peso de cada objeto (separar con espacio):")
for i in range(1, N + 1):
    parts = input().split()
    items.append(Item(i, float(parts[0]), float(parts[1])))

# Comenzamos programando la recurrencia mediante memoization
value1, taken1 = solve_memoization(items, capacity)
print(f"\nGanancia máxima: {value1}\n")
print("Lista de elegidos (1 se elige, 0 no se elige):")
print(taken1)

# Cuando termines tabulation, comenta el código anterior
# para desactivarlo (la llamada a solve_tabulation y los
# dos print) y descomenta las siguientes lineas para que
# programes la recurrencia mediante memoization.

# value2, taken2 = solve_memoization(items, capacity)
# print(value2, taken2)

# Cuando termines los dos ejercicios puedes activar estas
# lineas para comprobar que los dos dan exactamente los
# mismos resultados.

# assert value1 == value2
# assert taken1 == taken2