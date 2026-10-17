def solve(monedas, valor):
    mon_val = []
    counter = 0
    elecciones = []
    for pos, value in enumerate(monedas):
        mon_val.append((pos + 1, value))
    mon_val = sorted(mon_val, key = lambda x: x[1], reverse = True)

    for opciones in mon_val:
        if counter + opciones[1] <= valor:
            counter += opciones[1]
            elecciones.append(opciones[0])

    return elecciones

if __name__ == "__main__":
    first_line = input().split()
    num_coins = int(first_line[0])
    change = int(first_line[1])

    coins = []
    for j in range(1, num_coins + 1):
        parts = input().split()
        coin = int(parts[0])
        coins.append(coin)

    solutions = solve(coins, change)
    print(solutions)
