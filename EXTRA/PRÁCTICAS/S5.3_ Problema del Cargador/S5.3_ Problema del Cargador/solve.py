#!/usr/bin/env python
# -*- coding: utf-8 
import networkx as nx

def solve(input_list, voltage):
    solutions_list = []

    # Programa tu código aquí
    # ...
    
    #CREAMOS UN GRAFO Y LA LISTA DE SOLUCIONES TEMPORALES
    graph = nx.Graph()
    for edges in input_list:
        edge = edges.split()
        graph.add_edge(int(edge[0]), int(edge[1]))
    soluciones_t = []
    temporal = []
    tamaño_maximo = 1000000
    
    #CREAMOS EL PROGRAMA PRINCIPAL
    def dfs(node, tamaño_actual):
        nonlocal tamaño_maximo
        #Caso base para ahorrar iteraciones
        if tamaño_actual > tamaño_maximo:
            return
        
        #Caso final, nodo = 13
        if node == voltage:
            temporal.append(node)
            soluciones_t.append(temporal.copy())
            if tamaño_maximo > tamaño_actual + 1:
                tamaño_maximo = tamaño_actual + 1
            temporal.pop()
            return
            
        #Añadimos a la lista de posibles soluciones y llamamos al dfs
        temporal.append(node)
        tamaño_actual += 1
        
        for vecino in graph.neighbors(node):
            if (vecino not in temporal) and (vecino > node):
                dfs(vecino, tamaño_actual)
        
        #Que pasa si se termina de iterar
        temporal.pop()
        tamaño_actual - 1
        return

    #LLAMAMOS AL DFS CON EL VOLTAJE INICIAL CONOCIDO Y UN TAMAÑO
    dfs(0, 0)
        
    #COMPROBAMOS QUE LAS SOLUCIONES SEAN DEL TAMAÑO ADECUADO
    for soluciones in soluciones_t:
        ultimo_temporal = []
        if len(soluciones) == tamaño_maximo:
            for indice in range(0, len(soluciones) - 1):
                ultimo_temporal.append((soluciones[indice], soluciones[indice+1]))
            solutions_list.append(ultimo_temporal)
    
    
    return solutions_list