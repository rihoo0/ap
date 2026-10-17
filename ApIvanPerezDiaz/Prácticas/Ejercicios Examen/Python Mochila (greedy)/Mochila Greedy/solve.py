def solve(items, capacity):
    taken = [0] * len(items)
    total_value = 0

    def densidad(item):
        data = item[0] / item[1]
        return data

    indexed_items = []
    for i in range(len(items)):
        indexed_items.append((i, items[i]))

    sorted_indexed_items = sorted(indexed_items, key=lambda x: densidad(x[1]), reverse=True)

    for index, (value, weight) in sorted_indexed_items:
        if weight <= capacity:
            taken[index] = 1
            total_value += value
            capacity -= weight

    selected = []
    for i in range(len(items)):
        if taken[i] == 1:
            selected.append(i + 1)

    return selected, total_value

