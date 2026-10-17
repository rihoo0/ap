#!/usr/bin/env python
# -*- coding: utf-8 -*-
import networkx as nx

def solve(input_list):
    num_solutions = 0
    all_paths = []
    #PRIMERO CREAMOS EL GRAFO
    graph = nx.Graph()
    for edges in input_list:
        edge = edges.split('-')
        graph.add_edge(edge[0], edge[1])
        
    #COMENZAMOS EL PROGRAMA
    temporal = []
    m_unic = ""
    def dfs(node):
        nonlocal m_unic
        nonlocal num_solutions
        #CASO BASE SE LLEGA A END
        if node == "end":
            temporal.append(node)
            all_paths.append(temporal.copy())
            num_solutions += 1
            temporal.pop()
            return
        
        #SI ES MINÚSCULA, YA ESTÁ, Y YA HAY OPTRA MINÚSCULA REPETIDA
        if not node.isupper() and node in temporal and m_unic != "":
            return
        
        #SI ES MINÚSCULA, YA ESTÁ, Y NO HAY OTRA MINÚSCULA REPETIDA
        elif not node.isupper() and node in temporal and m_unic is "":
            m_unic = node
            temporal.append(node)
            
        #SI ES MAYÚSCULA O MINÚSCULA PERO NO ESTÁ EN TEMPORAL
        else:
            temporal.append(node)        
        
        #COMPROBAMOS SUS VECINOS
        for vecino in graph.neighbors(node):
            if vecino != "start":
                dfs(vecino)
        
        #SI LLEGAS HASTA AQUÍ, HACES POP Y RETURN PARA SEGUIR POR OTRA RAMA
        current = temporal.pop()
        if current == m_unic:
            m_unic = ""
        return


    #COMENZAMOS EL DFS POR START
    dfs("start")
    return num_solutions, all_paths