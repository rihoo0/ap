from my_iterator import *

def solve(capacity, input_list):
    best_value = 0
    solution = []
    
    # Resuelve aqui tu ejercicio
    # ...
    
    #PRIMERO CREAMOS EL ITERADOR Y EL GENERADOR
    iterador = My_Iterator(len(input_list), 2)
    generador = iterador.next()
    
    #Desplazador + array temporal + solución temporal
    for values in generador:
        sol_indices = []
        temporal = []
        peso = 0
        #PONEMOS LA COMBINACIÓN EN TEMPORAL
        for obj in range(0, len(input_list)):
            if values[obj] == 1 and peso <= capacity:
                lista = input_list[obj].split()
                temporal.append(int(lista[0]))
                sol_indices.append(obj + 1)
                peso += int(lista[1])
        #SI LA SUMA DE SUS VALORES ES MAYOR QUE EL MÁXIMO ACTUAL, CAMBIAMOS
        if sum(temporal) > best_value and peso <= capacity:
            solution = sol_indices.copy()
            best_value = sum(temporal)
    
    
    return best_value, solution