from simple_stack import Stack

def solve(coins, change):
    """
    Devuelve una lista con los índices de las monedas seleccionadas para hacer el cambio exacto.
    Si no hay monedas o el cambio es 0, devuelve None.
    """

    if len(coins) == 0 or change == 0:
        return None

    stack = Stack()
    stack.push((0, change, []))

    # Búsqueda en profundidad iterativa
    while not stack.isEmpty():
        start, current_change, current_sol = stack.pop()

        # Si hemos conseguido el cambio exacto, devolvemos la solución
        if current_change == 0:
            return current_sol

        # Recorrer las monedas empezando desde el índice actual
        for i in range(start, len(coins)):
            if coins[i] <= current_change:
                new_solution = current_sol + [i + 1]
                new_start = i + 1
                new_current_change = current_change - coins[i]
                stack.push((new_start, new_current_change, new_solution))

    return None
