import minigraph as nx

def check_cycle(tree, new_edge):
    #PRIMERO COMPROBAMOS QUE LA ARISTA NO ESTÉ REPETIDA
    if new_edge in tree.edges():
        return False
    
    #PRIMERO AÑADIMOS LA ARISTA NUEVA
    tree.add_edge(new_edge[0], new_edge[1], weight = new_edge[2])
    
    def dfs(node, vecino_anterior):
        #CASO BASE PARA RETORNAR TRUE
        for vecino in tree.neighbors(node):
            if vecino == new_edge[0] and vecino != vecino_anterior:
                comprobante == True
                return
        
        #LLAMAS AL DFS CON TUS VECINOS
        for vecino in tree.neighbors(node):
            if vecino != vecino_anterior:
                dfs(vecino, node)
        #Se te acaban los vecinos
        return
    
    
    
    comprobante = False
    dfs(new_edge[0], None)

    return comprobante


def solve(input_list):
    tree_edges_list = []
    #PRIMERO CREAMOS EL GRAFO
    graph = nx.Graph()
    for edges in input_list:
        edge = edges.split()
        check_cycle(graph, edge)
        
    #CREAMOS AQUÍ OTRO DFS QUE ALMACENE TODAS LAS SOLUCIONES, Y SE VAYAN PURGANDO
    maximo = 100000
    temporal = []
    sol_temporal = []
    def dfs(node, peso):
        nonlocal maximo
        nonlocal tree_edges_list
        #RECORREMOS TODO HASTA QUE NOS QUEDEMOS SIN VECINOS
        for vecino in graph.neighbors(node):
            if vecino not in temporal:
                a_node = graph.edges(node, data = True)
                v_node = graph.edges(vecino, data = True)
                final = 0
                for arista in a_node:
                    for v_arista in v_node:
                        if arista[0] == v_arista[1] and arista[1] == v_arista[0]:
                            final = arista
                            sol_temporal.append(arista)
                peso_actual = peso + int(final[2]['weight'])
                temporal.append(vecino)
                dfs(vecino, peso_actual)
        
        #CUANDO NOS QUEDEMOS SIN VECINOS
        if peso < maximo:
            maximo = peso
            tree_edges_list = sol_temporal.copy()
        temporal.pop()
        if len(sol_temporal) > 0:
            sol_temporal.pop()
        return

    temporal.append(graph.nodes()[0])
    dfs(graph.nodes()[0], 0)

    
    # retorna una lista con las aristas del árbol de expansión mínima.
    # main.py recorrerá esta lista para calcular la suma de las aristas.
    return tree_edges_list
