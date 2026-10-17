def solve(input_list):
    almacen = []
    alm_enteros = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    for frases in input_list:       #Recorremos las listas
        temporal_i = ""
        temporal_f = ""
        contador = 0        
        for i in frases:            #Recorremos las frases
            if i in alm_enteros:
                if temporal_i == "":
                    temporal_i = i
                else:
                    temporal_f = i
        #Termina la frase y almacenamos la string
        if temporal_f == "":
            almacen.append(temporal_i + temporal_i)   
        else:
            almacen.append(temporal_i + temporal_f)            
    
    #Ahora recorremos, y sumamos los dígitos
    suma = 0
    for i in almacen:
        suma += int(i)
    
    return suma