import networkx as nx
from simple_queue import *

def solve(graph):
    """
    Calcula los componentes conectados. Retorna una lista
    de listas donde cada sublista contiene los componentes
    conectados.
    """
    soluciones = []
    soluciones_t = []
    visibles = []
    cola = Queue()
    
    def bfs(node):
        current = cola.dequeue()
        temporal.add(node)
        #MIRAMOS SUS VECINOS Y LOS METEMOS EN EL ARRAY
        for vecino in graph.neighbors(node):
            if vecino not in visibles:
                cola.enqueue(vecino)
                visibles.append(vecino)
                bfs(vecino)    
                
        if temporal not in soluciones_t:
            soluciones_t.append(temporal)
    
    #PRIMERO MIRAMOS EN TODOS LOS NODOS
    for node in graph.nodes():
        #PARA CADA NODO MIRAMOS TODOS SUS VECINOS Y LOS VECINOS DE ESTOS
        temporal = set()
        if node not in visibles:
            visibles.append(node)
            cola.enqueue(node)
            bfs(node)
            
    #FINALMENTE COMPROBAMOS QUE UNA SOLUCIÓN NO SEA PARTE DE OTRA
    for solucion in soluciones_t:
        if not any(solucion < comprobante for comprobante in soluciones_t):
            soluciones.append(list(solucion))

    return soluciones