from solve import *

num_coins = 6
change = 12

coins = [6, 2, 6, 10, 10, 2]

solutions = solve(coins, change)

if solutions:
    print(sorted(solutions))

    if len(solutions) == 1:
        print('1 solución')
    else:
        print(len(solutions), 'soluciones')

else:
    print('No hay solucion')