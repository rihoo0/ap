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

    # solve it here!    
    base = num_queens
    temporal = [-10] * base
    
    def dfs(value, pos):
        #Caso base-> números en misma línea
        if value in temporal:
            return
        """
        if pos == 0:
        #Comprobamos que no toque ninguna diagonal
            if value + 1 == temporal[pos + 1]: 
                return
        #Ahora a la inversa
            if value - 1 == temporal[pos + 1]: 
                return           
        
        elif pos == base - 1:
        #Comprobamos que no toque ninguna diagonal
            if value - 1 == temporal[pos - 1]: 
                return
        #Ahora a la inversa
            if value + 1 == temporal[pos - 1]: 
                return             
        
    
        #Comprobamos que no toque ninguna diagonal
        else:
            if (value + 1 == temporal[pos + 1]) or(value - 1 == temporal[pos - 1]): 
                return
        #Ahora a la inversa
            if (value + 1 == temporal[pos - 1]) or(value - 1 == temporal[pos + 1]): 
                return    
        """
        
        #Comprobamos todo en orden normal
        for pocision in range(pos + 1, base):
            if (value + pocision == temporal[pocision]) or (value - pocision == temporal[pocision]): 
                return            
        #Comprobamos todo en orden inverso
        desplazador = pos - 1
        sum_res = 1
        while desplazador >= 0:
            if (value + sum_res == temporal[desplazador]) or (value - sum_res == temporal[desplazador]): 
                return       
            desplazador -= 1
            sum_res += 1
        
        
        #Si pasa los casos se almacena y se hace con los siguientes números
        temporal[pos] = value
        #Si ese es el número final
        if pos == base - 1:
            solutions_list.append(temporal.copy())
            temporal[pos] = -10
            return
        
        for values in range(0, base):
            dfs(values, pos + 1)
        
        #Si llegan hasta aquí, hay que eliminar algo
        temporal[pos] = -10
        return
        
        
    for values in range(0, base):
        dfs(values, 0)
        
    
    return solutions_list