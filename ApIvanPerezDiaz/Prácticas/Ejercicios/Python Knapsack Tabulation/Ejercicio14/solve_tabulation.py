import numpy as np

def solve_tabulation(items, capacity):
    taken = [0] * len(items)
    table = np.zeros((len(items)+1,capacity+1), dtype=int)

    def fill_table():
        """Buscamos la mejor solución rellenando la tabla bottom-up."""
        for i in range(1, len(items) + 1):    # Recorremos los items de la tabla
            for w in range(1, capacity + 1):     # Recorremos hasta la capacidad

                # Si podemos coger el item probamos la mejor solución
                if items[i - 1].weight <= w:
                    skip_current = table[i - 1][w]
                    take_current = table[i - 1][w - items[i - 1].weight] + items[i - 1].value
                    table[i][w] = max(skip_current, take_current)

                # Si no podemos cogerlo mantenemos la solución
                else:
                    table[i][w] = table[i - 1][w]

        return table[-1][capacity]


    def fill_taken():
        """Rellenamos la tabla taken con los items seleccionados."""
        w = capacity

        for i in range(len(items), 0, -1):  # Recorremos la tabla al revés
            if table[i][w] != table[i - 1][w]:  # Si el número ha cambiado, se ha elegido el item
                taken[i - 1] = 1
                w -= items[i - 1].weight

    max_value = fill_table()
    fill_taken()
    return max_value, taken