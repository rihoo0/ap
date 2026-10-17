def partition(items, left_pos, right_pos):
    """
        items: lista no vacía que sólo contiene números enteros
     left_pos: posición del primer elemento de la sublista de items
    right_pos: posición del ultimo elemento de la sublista de items

    Dada una lista no vacía de números enteros (items) programa el
    algoritmo de partición para QuickSort utilizando como pivote el
    elemento más a la izquierda de la sublista de items que hay entre
    las posiciones left_pos y right_pos (ámbas incluidas).

    Retorna la posición definitiva del pivote en la lista de items.

    Ejemplo:
               Entrada               Salida
       ----------------------     -------------
           items = [20,30,10]      [10,20,30]
        left_pos = 0               return 1 # Posición final del pivote
       right_pos = 2

     En este ejemplo la sublista es la lista completa (left_pos = 0,
     right_pos = 2), el pivote es el valor 20 y la función retorna
     la lista de items modificada tras la partición y el valor 1
     que es la posición final del pivote 20 en la lista de salida.
    """

    pivote = left_pos
    left_pos += 1
    while left_pos <= right_pos:
        if items[right_pos] < items[pivote] and items[left_pos] >= items[pivote]:
            tmp = items[left_pos]
            items[left_pos] = items[right_pos]
            items[right_pos] = tmp   
            
        if items[left_pos] < items[pivote]:
            left_pos += 1
        
        if items[right_pos] > items[pivote]:
            right_pos -= 1
                  
    
    tmp = items[right_pos]
    items[right_pos] = items[pivote]
    items[pivote] = tmp
    
    return right_pos