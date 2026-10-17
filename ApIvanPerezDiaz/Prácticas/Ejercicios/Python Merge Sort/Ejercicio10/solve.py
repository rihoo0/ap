def solve(items):
    """
    Sort the given list of items in ascending order
    """

    if len(items) % 2 == 0:
        print("Lista de items par")
    else:
        print("Lista de items impar")

    def merge(items, left, mid, right):
        sub_left = items[left:mid + 1]
        sub_right = items[mid + 1:right + 1]
        i = 0
        j = 0
        k = left

        while i < len(sub_left) and j < len(sub_right):
            if sub_left[i] <= sub_right[j]:
                items[k] = sub_left[i]
                i += 1
            else:
                items[k] = sub_right[j]
                j += 1
            k += 1

        while i < len(sub_left):
            items[k] = sub_left[i]
            i += 1
            k += 1

        while j < len(sub_right):
            items[k] = sub_right[j]
            j += 1
            k += 1

    def merge_sort(data, left, right):
        if left < right:
            mid = (left + right) // 2
            merge_sort(data, left, mid)
            merge_sort(data, mid + 1, right)
            merge(data, left, mid, right)
        return

    centro = items[len(items) // 2]
    print(f"Centro: {centro}\n")
    merge_sort(items, 0, len(items) - 1)
    return