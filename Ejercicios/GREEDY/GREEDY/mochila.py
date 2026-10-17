def solve(capacidad, valores):
    ordenada = []
    controlador = 0
    premios = {}
    recompensa = 0
    pos = 1

    for fila in valores:
        valor, peso = fila.split()
        ordenada.append((pos, int(peso), int(valor), int(valor)/ int(peso)))
        pos += 1

    ordenada = sorted(ordenada, key = lambda x:x[3], reverse = True)

    for pos, peso, valor, densidad in ordenada:
        if controlador + peso < capacidad:
            controlador += peso
            recompensa += valor
            premios[pos] = 1

        else:
            sobra = capacidad - controlador
            fraccion = sobra/peso
            recompensa += (valor * fraccion)
            premios[pos] = fraccion
            break

    return premios, recompensa

if __name__ == "__main__":

    first_line = input().split()
    num_items = int(first_line[0])
    capacity = int(first_line[1])

    input_list = []
    for j in range(num_items):
        input_list.append(input())

    best_value, solution = solve(capacity, input_list)

    print(f"{solution} {best_value}")