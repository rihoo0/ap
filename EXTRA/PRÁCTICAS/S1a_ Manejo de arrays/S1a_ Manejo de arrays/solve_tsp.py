def order_crossover(parent1, parent2, lower_bound, upper_bound):
    child1 = []
    tamaño = len(parent2)
    #Establecemos el tamaño del array
    for i in range(0, tamaño):
        child1.append(0)
    #Ponemos las letras del padre
    for i in range(lower_bound, upper_bound):
        child1[i] = parent1[i]
    #Continuamos con la de la madre hasta que se acabe el array
    #guardamos el índice en una variable
    indice = 0
    for i in range(upper_bound, tamaño):
        if parent2[i] not in child1:
            child1[i] = parent2[i]
            indice = i
        else:
            if i + 1 < tamaño - 1:
                for x in range(i + 1, tamaño):
                    if parent2[x] not in child1:
                        child1[i] = parent2[x]
                        indice = x
                        break
            else:
                for x in range(0, tamaño):
                    if parent2[x] not in child1:
                        child1[i] = parent2[x]
                        indice = x
                        break
    #Repetimos para el inicio del array
    for i in range(0, lower_bound):
        if indice < tamaño:
            for x in range(indice, tamaño):
                if parent2[x] not in child1:
                        child1[i] = parent2[x]
                        indice = x
                        break
        else:
            for x in range(0, tamaño):
                if parent2[x] not in child1:
                    child1[i] = parent2[x]
                    indice = x
                    break
    
    return child1