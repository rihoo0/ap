import minigraph as nx

def rlf_graph_coloring(graph):

    nodes = set(graph.nodes())
    colors = {} # Dicciónario key= nodo, value= color
    color = 0 # Empezamos por el color 0

#Escribe el código a partir de aquí
#_________________________________________________________________________
    #PRIMERO BUSCAMOS EL NODO QUE TENGA EL MÁXIMO GRADO
    while len(nodes) > 0:
        U = set()
        maximo = 0
        for nd in nodes:
            grado_act = len(graph.edges(nd))
            if grado_act > maximo:
                maximo = grado_act
                node = nd
        #AHORA NODE ES EL NODO CON EL GRADO MÁS ALTO
        U.add(node)   
        #INCLUIMOS TAMBIÉN LOS QUE NO ESTÁN CONECTADOS A EL
        for nd in nodes:
            ley = True
            for aristas in graph.edges(node):
                if nd in aristas:
                    ley = False
                    break
            if ley == True:
                U.add(nd)
                
        #AHORA EXTRAEMOS Y PINTAMOS (ANTES DE EXTRAER COMPROBAMOS QUE NO HAYAN ADYACENTES)
        final_U = set()
        eliminados = set()
        if len(U) == 1:
            final_U = U.copy()
        for nodo in U:
            if nodo not in eliminados:
                final_U.add(nodo)  # Lo dejamos
                # Eliminamos todos sus vecinos en U (para que no se agreguen después)
                for vecino in graph.neighbors(nodo):
                    if vecino in U:
                        eliminados.add(vecino)
                
        for nodos in final_U:
            nodes.remove(nodos)
            colors[nodos] = color
        #CUANDO HAYAMOS TERMINADO DE EXTRAER AUMENTAMOS EL COLOR
        color += 1
        
#_________________________________________________________________________
    
    # Ordenamos el diccionario de colores por número de nodo
    sorted_dict = {k: colors[k] for k in sorted(colors)}
    print(sorted_dict)
    
    # Devolvemos los valores del diccionario ordenado en una lista
    return list(sorted_dict.values())
