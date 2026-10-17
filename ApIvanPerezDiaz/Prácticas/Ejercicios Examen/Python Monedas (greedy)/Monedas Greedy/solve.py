from sys import maxsize as infinite

def solve(coins, change):
    solution = []
    sol_ret = []

    def reversed_merge_sort(array):
        if len(array) <= 1:
            return array

        changed = []

        mid = len(array) // 2
        left = reversed_merge_sort(array[:mid])
        right = reversed_merge_sort(array[mid:])

        idx_l, idx_r = 0, 0

        while idx_l < len(left) and idx_r < len(right):
            if left[idx_l] > right[idx_r]:
                changed.append(left[idx_l])
                idx_l += 1
            else:
                changed.append(right[idx_r])
                idx_r += 1

        while idx_l < len(left):
            changed.append(left[idx_l])
            idx_l += 1

        while idx_r < len(right):
            changed.append(right[idx_r])
            idx_r += 1

        return changed

    sorted_coins = reversed_merge_sort(coins)

    for i in range(len(sorted_coins)):
        if sorted_coins[i] <= change:
            solution.append(sorted_coins[i])
            change -= sorted_coins[i]

    if change != 0:
        return None

    for i in range(len(coins)):
        if coins[i] in solution:
            sol_ret.append(i + 1)

    return sol_ret, solution


