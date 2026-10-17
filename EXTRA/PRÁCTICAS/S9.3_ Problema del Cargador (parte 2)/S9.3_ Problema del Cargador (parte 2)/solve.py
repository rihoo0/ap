import networkx as nx

def solve(input_list, voltage, N):
    #PRIMERO CREAMOS EL GRAFO, AQUÍ ESTÁ LA DIFICULTAD AÑADIDA
    graph = nx.DiGraph()
    for edges in input_list:
        edge = edges.split()
        graph.add_edge(int(edge[0]), int(edge[1]))
        """
        for sublista in input_list:
            sub = sublista.split()
            if abs(int(edge[1]) - int(sub[0])) <= N and int(edge[1]) - int(sub[0]) < 0 :
                graph.add_edge(int(edge[1]), int(sub[0]))"""
    
    sol = 0
    soluciones = []
    temporal = []
    tamaño_m = 10000000
    def dfs(node):
        nonlocal tamaño_m
        nonlocal sol
        #CASO BASE RETURN
        if node == voltage:
            #temporal.append(node)
            #soluciones.append(temporal.copy())
            #if tamaño_m > len(temporal):
            #    tamaño_m = len(temporal)
            sol += 1
            #temporal.pop()
            return
        
        #CASO PARA PURGAR
        #if tamaño_m < len(temporal):
        #    return
        
        #AÑADIMOS A TEMORAL
        temporal.append(node)
        
        #BUSCAMOS LOS VECINOS
        for i in range(0, N + 1):
            posible_node = node + i
            if posible_node in graph.nodes():
                for vecino in graph.successors(posible_node):
                    #if vecino not in temporal and vecino > posible_node:
                        dfs(vecino)
        
        #NO QUEDAN VECINOS
        temporal.pop()
        return
    
    #COMENZAMOS EL PROGRAMA CON EL VOLTAFE INICIAL
    dfs(0)
    
    #NO HAY QUE CREAR UN ARRAY QUE SEA LA SOLUCIÓN, EN ESTE CASO, ES SOLO CONTAR
    #SOLUCIONES

    return sol