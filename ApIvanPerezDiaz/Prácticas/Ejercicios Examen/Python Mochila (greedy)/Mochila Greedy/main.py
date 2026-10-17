from solve import *

items_count  = 4
capacity     = 11

items = [(8, 4), (10, 5), (15, 8), (4, 3)]

taken, value = solve(items, capacity)

if taken:
   print(f'{sorted(taken)}:{value}')
else:
   print('No solution')