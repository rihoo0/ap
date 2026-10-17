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

    # solve it here!    
    #PRIMERO CREAMOS EL ITERADOR
    N = num_queens
    iterador = My_Iterator(N, N)
    generador = iterador.next()
    
    for array in generador:
        ley = False
        #Nos aseguramos de que no se repita un valor(no hayan reinas en = fila)
        temporal = []
        for valor in array:
            if valor in temporal:
                ley = True
                break
            temporal.append(valor)
        if ley == True:
            continue
            
        #Creamos un desplazador para comprobar valores de la diagonal
        origen = 1
        for valor in array:
            desplazador_d = 1
            desplazador_pos = origen
            while desplazador_pos < N:
                if array[desplazador_pos] == valor + desplazador_d:
                    ley = True
                    break
                if array[desplazador_pos] == valor - desplazador_d:
                    ley = True
                    break                
                desplazador_d += 1
                desplazador_pos += 1
            
            if ley == True: 
                break
            
            origen += 1
        
        if ley == True:
            continue
        
        #Creamos un desplazador para comprobar valores de la diagonal inversa
        origen = N - 2
        for valor in reversed(array):
            desplazador_d = 1
            desplazador_pos = origen
            while desplazador_pos >= 0:
                if array[desplazador_pos] == valor + desplazador_d:
                    ley = True
                    break
                if array[desplazador_pos] == valor - desplazador_d:
                    ley = True
                    break                
                desplazador_d += 1
                desplazador_pos -= 1
            
            if ley == True: 
                break
            
            origen -= 1
        
        if ley == True:
            continue        
                
        
        solutions_list.append(array.copy())


    return solutions_list
