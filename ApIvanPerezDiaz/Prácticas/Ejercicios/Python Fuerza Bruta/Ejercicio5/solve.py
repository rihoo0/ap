import my_iterator
from my_iterator import *

def solve(num_queens):
    """
    Using your brute force iterator compute all the
    solutions to place the given number of queens in
    a square board.

    :param num_queens: number of queens to place in the board
    :return: list of lists containing all the solutions

    For example, if num_queens = 4 there are two solutions,
    and it returns:
       solutions_list = [ [1, 3, 0, 2], [2, 0, 3, 1] ]

    """

    solutions_list = []

    iterator = my_iterator.My_Iterator(num_queens, num_queens)      # Se crea un iterador con el tablero

    for conf in iterator.next():                            # Bucle para las combinaciones posibles
        valid = True                                        # variable inicializada en verdadero
        for reina1 in range(num_queens):                    # se coloca la primera reina del tablero
            for reina2 in range(reina1 + 1, num_queens):    # se coloca la segunda reina del tablero
                if conf[reina1] == conf[reina2] or abs(conf[reina1] - conf[reina2]) == abs(reina1 - reina2):
                    # Se comprueba que no esté en la misma fila y después en la misma diagonal
                    valid = False                           # En caso de que se den algunas de las cosas se pone en falso
                    break                                   # Termina la ejecucion
            if not valid:                                   # Si no es valido rompe
                break

        if valid:                                           # Si es válido se mete en la lista de las soluciones
            solutions_list.append(conf)
    return solutions_list