def order_crossover(parent1, parent2, lower_bound, upper_bound):
    child1 = []
    aux = []

    for i in parent1[lower_bound:upper_bound]:
        aux.append(i)

    for i in parent2[:lower_bound]:
        current = i + 3
        if current not in aux:
            child1.append(current)

    for i in aux:
        child1.append(i)

    for i in parent2[upper_bound:]:
        if i not in aux and len(child1) < len(parent1):
            child1.append(i)

    if len(child1) < len(parent1):
        for i in parent2:
            if i not in aux:
                child1.append(i)
                if len(child1) == len(parent1):
                    break

    return child1
