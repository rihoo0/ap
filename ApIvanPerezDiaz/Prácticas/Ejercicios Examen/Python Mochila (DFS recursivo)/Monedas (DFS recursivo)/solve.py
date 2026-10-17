from sys import maxsize as infinite
from simple_stack import *


def solve(coins, change):
    solutions_list = []
    stack = Stack()

    if len(coins) == 0 or change == 0:
        return None

    def backtrack(stack):
        if stack.isEmpty():
            return

        start, current_change, current_sol, used_coins = stack.pop()

        if current_change == 0:
            solutions_list.append(current_sol)
            return

        for i in range(start, len(coins)):
            if coins[i] <= current_change:
                if coins[i] not in used_coins:
                    new_solution = current_sol + [i + 1]
                    new_used_coins = used_coins.copy()
                    new_used_coins.add(coins[i])
                    new_current_change = current_change - coins[i]
                    new_start = i + 1
                    stack.push((new_start, new_current_change, new_solution, new_used_coins))
                    backtrack(stack)

    stack.push((0, change, [], set()))
    backtrack(stack)

    if len(solutions_list) == 0:
        return None

    return solutions_list
