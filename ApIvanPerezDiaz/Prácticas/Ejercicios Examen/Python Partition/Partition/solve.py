def partition(items, low, high):
    """Pivote como primer elemento."""
    pivot = low
    i = low + 1

    for j in range(low + 1, high + 1):
        if items[j] <= items[pivot]:
            i += 1
            items[i], items[j] = items[j], items[i]
    items[i - 1], items[low] = items[low], items[i - 1]
    return i - 1


#def partition(items, low, high):
#    """Pivote como ultimo elemento."""
#    pivot = high
#    i = low - 1

#    for j in range(low, high):
#        if items[j] <= items[pivot]:
#            items[i], items[j] = items[j], items[i]
#            i += 1
#    items[i + 1], items[high] = items[high], items[i + 1]
#    return i + 1

