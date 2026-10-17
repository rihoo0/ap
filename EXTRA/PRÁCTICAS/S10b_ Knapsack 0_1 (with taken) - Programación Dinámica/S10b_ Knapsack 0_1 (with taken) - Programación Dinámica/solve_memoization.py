def solve_memoization(items, capacity):
    taken = []
    mem={}

    def t(n,w):
        # Primera fase: Calculamos la recurrencia guardando en
        # el diccionario la solución optima de cada subproblema.
        #   Aviso: Para resolver este ejercicio no es valido
        #          utilizar el soporte de @functools
        # ...
        
        key = n
        
        if key not in mem:
            if n <= 0:
                mem[(key, w)] = 0
            elif items[n][2] > w:
                mem[(key, w)] = t(n - 1, w)
                
            else:
                peso_yes = w - items[n][2]
                mem[(key, w)] = max(t(n - 1, peso_yes) + items[n][1], t(n - 1, w))
        
        
        return mem[(key, w)]

    def fill_taken():
        # Segunda fase: Rellenamos la lista 'taken' con el
        # indice de los items elegidos.
        # ...

        return

    n = len(items)-1

    max_benefit = t(n,capacity)
    fill_taken()

    return max_benefit, taken
    