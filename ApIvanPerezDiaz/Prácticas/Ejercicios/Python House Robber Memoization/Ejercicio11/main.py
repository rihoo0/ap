from solve_memoization import *
from solve_tabulation  import *

print("\nMeter el número de casas:")
item_count = int(input())

print("Meter el valor potencial de cada casa:")
items = []
for i in range(1, item_count+1):
    parts = input().split()
    items.append(int(parts[0]))

# Comenzamos programando la recurrencia mediante memoization
value1, taken1 = solve_memoization(items)
print(f"\nMejor valor: {value1}")
print(f"Casas elegidas: {taken1}")
