import networkx as nx

def solve(input_list):
    num_solutions = 0
    all_paths = []
    #PRIMERO CREAMOS UN GRAFO
    graph = nx.Graph()
    for edges in input_list:
        edge = edges.split('-')
        graph.add_edge(edge[0], edge[1])
        
    """AHORA QUE TENEMOS EL GRAFO TENEMOS QUE HACER EL RECORRIDO
    QUE LO HAREMOS DE MANERA RECURSIVA"""
    
    def submarino(node):
        nonlocal num_solutions
        #Caso base se llega al nodo final
        if node == "end":
            num_solutions += 1
            pequeñin.append(node)
            all_paths.append(pequeñin.copy())
            pequeñin.pop()  #Eliminamos el último elemento y seguimos
            return
        
        #Si el nodo es mayúscula se añade
        """
        if node.isupper():
            pequeñin.append(node)"""
        
        #Si el nodo es minúscula hay que comprobar que no esté
        if not node.isupper() and node in pequeñin:
            return
        
        #El caso de las mayúsculas está comentado debido a que aquí se recoge
        #ese caso + el caso de que sea minúscula y no esté añadida
        
        else:
            pequeñin.append(node)
        
        #Miramos los vecinos y llamamos al submarino
        for vecino in graph.neighbors(node):
            submarino(vecino)
            #return
        
        pequeñin.pop()
        return


    #Necesitaremos un array para ir acumulando caminos pequeños
    pequeñin = []
    submarino("start")
        
            

    return num_solutions, all_paths