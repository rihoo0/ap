def solve(num_queens):
    """
    Using backtracking compute all the solutions to place the
    given number of queens in a square board.

    :param num_queens: number of queens to place in the board
    :return: list of lists containing all the solutions

    For example, if num_queens = 4 there are two solutions,
    and it returns:
       solutions_list = [ [1, 3, 0, 2], [2, 0, 3, 1] ]

    """

    solutions_list = []

    def isValid(queens, row, col):      # función para comprobar si es válido
        for i in range(row):
            if queens[i] == col or abs(queens[i] - col) == abs(i - row):
                return False
        return True


    def backtrack(queens, row):         # función para colocar las reinas
        if row == num_queens:
            solutions_list.append(queens.copy())
            return

        for col in range(num_queens):
            if isValid(queens, row, col):
                queens[row] = col
                backtrack(queens, row + 1)


    backtrack([-1] * num_queens, 0)     # Se inicializa con todas las reinas a -1

    return solutions_list