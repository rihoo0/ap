import networkx as nx

def rlf_graph_coloring(graph):

    nodes = set(graph.nodes())
    colors = {} # Dicciónario key= nodo, value= color
    color = 0 # Empezamos por el color 0

#Escribir el código a partir de aquí
#_________________________________________________________________________
   

#_________________________________________________________________________
    
    # Ordenamos el diccionario de colores por número de nodo
    sorted_dict = {k: colors[k] for k in sorted(colors)}
    
    # Devolvemos los valores del diccionario ordenado en una lista
    return list(sorted_dict.values())
