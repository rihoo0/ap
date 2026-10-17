def solve_tabulation(items):
    table = [0] * len(items)
    taken = []

    def fill_table():
        # Primera fase: Rellenamos la lista 'table' con las
        # soluciones de todos los subproblemas.
        
        aux = [1] * len(items)  # Longitud de subsecuencias

        for i in range(len(items) - 2, -1, -1):
            for j in range(i + 1, len(items)):
                if items[i] < items[j]:
                    aux[i] = max(aux[i], aux[j] + 1)

        max_length = max(aux)
        for i in range(len(items)):
            if aux[i] == max_length:
                table[i] = 1
                max_length -= 1
                if max_length == 0:
                    break
        return

    def fill_taken():
        # Segunda fase: Rellenamos la lista 'taken' con el
        # indice de los items elegidos.
        nonlocal taken

        for i in range(len(items)):
            if table[i] == 1:
                taken.append(i + 1)

        return

    fill_table()
    fill_taken()

    return len(taken), taken



