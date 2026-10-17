# Recurrencia del problema del ladrón
# -----------------------------------
#    t(n) = max (t(n-2) + v[n], t(n-1))
#    t(n) = 0		               : si n<0

def solve_memoization(items):
    mem = {}
    taken = []
    houses = []
    final = []
    def t(n):
        # Primera fase: Calculamos la recurrencia guardando en
        # el diccionario la solución optima de cada subproblema.
        # ...
        #   Aviso: Para resolver este ejercicio no es valido
        #          utilizar el soporte de @functools
        key = n

        if key not in mem: 
            if n <= 0:
                maximo = 0
            else:
                maximo = max(t(n - 2) + items[n], t(n- 1))
        
            mem[key] = maximo    
            
        return mem[key]

    def fill_taken():
        # Segunda fase: Rellenamos la lista 'taken' con el
        # indice de las casas elegidas por el ladrón para
        # obtener el máximo beneficio. En el ejemplo de las
        # transparencias el contenido de esta lista es: [2,5]
        # (la segunda casa y la quinta casa).
        # ...
        nonlocal items
        nonlocal taken
        comprobante = False
        
        if sum(taken) == max_benefit:
            taken = final.copy()
            return True
            
        for house in range(0,len(items)):
            if len(houses) == 0:
                taken.append(items[house])
                houses.append(house)
                final.append(house + 1)
                comprobante = fill_taken()                
            elif house not in houses and (houses[-1] != house - 1):
                if all(house > casa for casa in houses):
                    taken.append(items[house])
                    houses.append(house)
                    final.append(house + 1)
                    comprobante = fill_taken()
                            
            if comprobante:
                return True
        
        if comprobante:
            return True
        taken.pop()
        houses.pop()
        final.pop()
        return False
        

    n = len(items) - 1    
    
    max_benefit = t(n)
    fill_taken()
    
    return max_benefit, taken
