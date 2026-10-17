from simple_stack import Stack

def solve(items, median_index):

    items_copia = items.copy()

    #def partition(items, low, high):
    #    """Pivote como primer elemento."""
    #    pivot = low
    #    i = low + 1

    #    for j in range(low + 1, high + 1):
    #       if items[j] <= items[pivot]:
    #            items[i], items[j] = items[j], items[i]
    #            i += 1
    #    items[i - 1], items[low] = items[low], items[i - 1]
    #    return i - 1

    def partition(items, low, high):
        """Pivote como ultimo elemento."""
        pivot = high
        i = low- 1

        for j in range(low, high):
            if items[j] <= items[pivot]:
                i += 1
                items[i], items[j] = items[j], items[i]
        items[i + 1], items[high] = items[high], items[i + 1]
        return i + 1


    def iterative_quicksort(items):
        stack = Stack()
        stack.push((0, len(items) - 1))

        while not stack.isEmpty():
            low, high = stack.pop()
            if low < high:
                pivot = partition(items, low, high)
                stack.push((low, pivot - 1))
                stack.push((pivot + 1, high))

    iterative_quicksort(items_copia)
    mediana = items_copia[median_index]

    return mediana