import minigraph as nx

def solve(graph, from_node, to_node):
    path = []
    mem = {}
    #distancia = 10000000
    # Resuelve aqui el ejercicio
    def memo(node, distancia):
        #nonlocal distancia
        key = node
        if node == to_node:
            return 0 
        
        if key not in mem:
            #DISTANCIA NODO V = DISTANCIA ACTUAL + DISTANCIA HASTA DESTINO
            distancia_v = 0
            for nodo in graph.neighbors(node):
                aristas = graph.edges(node, data = True)
                for arista in aristas:
                    if nodo in arista:
                        distancia_v = arista[2]['weight']
                        x = distancia + distancia_v
                        dis = min(memo(nodo, x) + distancia_v, distancia)
                        
            mem[key] = dis
        
        return mem[key]
    
    #AHORA LA DISTANCIA MÍNIMA SERÁ LA MÁS PRÓXIMA A LA DEL VECINO DEL ND ORIGEN
    
    memo(from_node, 100000)
    # La variable path debe contener la ruta del camino más corto
    return mem, path
