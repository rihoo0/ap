def solve_memoization(items, capacity):
    taken = [0] * len(items)
    memoria = {}
    
    n = len(items) - 1
    w = capacity

    def fill_value(n, w):
        """Se calcula la recurrencia para oobtener la solucion top-bottom."""

        if (n, w) in memoria:
            return memoria[(n, w)]

        if n < 0 or w <= 0:
            return 0

        skip_current = fill_value(n - 1, w)
        take_current = 0
        if items[n].weight <= w:
            take_current = fill_value(n - 1, w - items[n].weight) + items[n].value

        memoria[(n, w)] = max(take_current, skip_current)
        return memoria[(n, w)]

    def fill_taken():
        """Se modifica el taken con los valores escogidos."""
        nonlocal n
        nonlocal w

        while n >= 0 and w > 0:
            if fill_value(n, w) != fill_value(n - 1, w):
                taken[n] = 1
                w -= items[n].weight
            n -= 1
        return

    max_benefit = fill_value(n, w)
    fill_taken()
    return max_benefit, taken
