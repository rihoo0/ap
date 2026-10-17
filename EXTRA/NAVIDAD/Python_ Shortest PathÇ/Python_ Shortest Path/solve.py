import networkx   as nx
from simple_queue import *

def bfs_path(graph, first_node, last_node):
    """
    Compute the shortest path from the first_node to the last_node
    of the non-directed graph G. Return a list with the nodes.
    """

    # solve it here!
    cola = Queue()
    route = []
    visibles = []
    
    #AÑADIMOS EL PRIMER NODO A  LA COLA Y A VISIBLES
    dis = {}
    dis[first_node] = (0, 0)
    visibles.append(first_node)
    
    cola.enqueue(first_node)
    distancia = 0
    maximo = 1000000
    
    while cola.size() > 0:
        #NODO ACTUAL = NODO FINAL DE LA COLA
        current = cola.dequeue()
        
        #CASO BASE NODO FINAL
        if current == last_node:
            maximo = dis[current][0]
        
        #SI LA DISTANCIA PASA EL MÁXIMO PURGAMOS
        if dis[current][0] > maximo:
            continue
        
        for vecino in graph.neighbors(current):
            if vecino in visibles:
                if dis[vecino][0] < dis[current][0] + 1:
                    continue
            else:
                visibles.append(vecino)
                cola.enqueue(vecino)
                dis[vecino] =  (dis[current][0] + 1, current)
        
    #AHORA RECORREMOS POR DISTANCIAS MÍNIMAS
    def minidfs(buscador):
        if buscador == first_node:
            return
        nextt = dis[buscador][1]
        route.append(nextt)
        minidfs(nextt)
        return
    
    route.append(last_node)
    minidfs(last_node)    
    
    
    return list(reversed(route))