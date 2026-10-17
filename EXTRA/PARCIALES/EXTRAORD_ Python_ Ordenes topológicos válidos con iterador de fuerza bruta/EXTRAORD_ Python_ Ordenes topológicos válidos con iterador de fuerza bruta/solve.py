
from my_iterator import *
import networkx as nx

def solve(input_list):
    solutions_list = []
    n_soluciones = 0
    # Resuelve aqui tu ejercicio
    # ...
    #CREAMOS EL DIGRAFO
    graph = nx.DiGraph()
    maximo = 0
    for edges in input_list:
        edge = edges.split()
        if maximo < int(edge[0]):
            maximo = int(edge[0])
        elif maximo < int(edge[1]):
            maximo = int(edge[1])
        graph.add_edge(int(edge[0]), int(edge[1]))
        
    #CREAMOS EL ITERADOR Y EL GENERADOR
    iterador = My_Iterator(len(input_list) + 1, maximo + 1)
    generador = iterador.next()
    
    #COMENZAMOS EL PROGRAMA
    for combinacion in generador:
        #SI HAY ELEMENTOS DUPLICADOS = ERROR
        if len(combinacion) != len(set(combinacion)):
            continue
        ley = True
        for indice in range(0, len(combinacion) - 1):
            #INDICE = INDICE DE UN NODO
            node = combinacion[indice]
            predecesores = graph.predecessors(node)
            sucesores = graph.successors(node)
            #SI LOS PREDECESORES APARECEN DESPUÉS DEL NODO = ERROR
            for predecesor in predecesores:
                for id_p in range(0, len(combinacion)):
                    if predecesor == combinacion[id_p] and indice < id_p:
                        ley = False
            if ley == False:
                break
            #SI LOS SUCESORES APARECEN ANTES DEL NODO = ERROR
            for sucesor in sucesores:
                for id_s in range(0, len(combinacion)):
                    if sucesor == combinacion[id_s] and indice > id_s:
                        ley = False            
            if ley == False:
                break
            
        if ley == False:
            continue
        
        #SI PASA TODAS LAS PRUEBAS
        n_soluciones += 1
        solutions_list.append(combinacion.copy())
    
    
    # Retorna el numero de soluciones y solutions_list, que es una
    # lista de listas con todas las soluciones (todos los ordenes
    # topológicos válidos del grafo)
    
    return n_soluciones, solutions_list
