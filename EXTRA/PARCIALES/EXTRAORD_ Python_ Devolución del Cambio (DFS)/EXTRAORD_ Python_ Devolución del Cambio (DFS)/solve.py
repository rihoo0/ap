from sys import maxsize as infinite

def solve(coins, change):
    solutions_list = []
    temporal = []
    maximo = 10000
    
    
    
    def dfs(id_coin, cantidad):
        cantidad_actual = cantidad + coins[id_coin] 
        nonlocal maximo
        #CASO BASE SE LLEGA A LO ESPERADO
        if cantidad_actual == change:
            if len(temporal) <= maximo:
                temporal.append(id_coin + 1)
                solutions_list.append(temporal.copy())
                maximo = len(temporal)
                temporal.pop()
            return
        
        #CASO SE PASA DE LO ESPERADO
        if cantidad_actual > change:
            return
        
        temporal.append(id_coin + 1)
        #SI NO HA ENTRADO EN NINGUNO DE ESOS CASOS, SE BUSCA LA SIGUIENTE MONEDA
        for monedas in range(id_coin + 1, len(coins)):
            #LLAMAMOS A DFS CON LA CANTIDAD ACTUAL Y EL SIGUIENTE ID
            dfs(monedas, cantidad_actual)  
        
        #SI NO SE CUMPLE NADA
        temporal.pop()
        return
    
    #LLAMAMOS AL DFS
    for c in range(0, len(coins)):
        dfs(c, 0)
    
    return solutions_list