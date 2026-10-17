#PRIMERO CREAMOS NUESTRA PROPIA CLASE NODO
class Node:
    def init(self, char, freq, height):
        self.char = char
        self.freq = freq
        self.height = height
        self.left = None
        self.right = None
        

def huffman(string):
    #PRIMERO ALMACENAMOS EN UN DICCIONARIO LOS CARÁCTERES
    dicc = {}
    for cr in string:
        if cr in dicc:
            dicc[cr] = dicc[cr] + 1
        else:
            dicc[cr] = 1
    #AHORA ORDENAMOS EL ARRAY EN ORDEN ASCENDIENTE DE FREQ
    diccionario = dict(sorted(dicc.items(), key = lambda item: item[1], reverse = False))
    #AHORA CREAMOS NUESTRA LISTA DE NODOS PARA CADA VALOR EN EL DICC
    nodes = []
    for char, freq in diccionario.items():
        nodes.append(Node(char, freq, 0))
    
    #AHORA COMENZAMOS EL BUCLE SEGÚN EL ALGORITMO DE HUFFMAN
    merge = 0
    while len(nodes) > 1:
        iz = nodes.pop()
        dr = nodes.pop()
        merge = Node(None, iz.freq + dr.freq, max(iz.height, dr.height) + 1)
        merge.left = iz
        merge.right = dr
        
        nodes.append(merge)
        #AHORA REORDENAMOS LA LISTA, LOS NODOS EXTRAIDOS DEBEN SER LOS DE < FRQ
        nodes = list(sorted(nodes, key = lambda: node.freq))
    
    return merge.height
    
    
    