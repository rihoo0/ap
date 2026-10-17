from logging import NullHandler

import networkx as nx
class Node:

    def _init_(self, char, freq, height):
        self.char = char
        self.freq = freq
        self.height = height
        self.left = None
        self.right = None

def Huffman(String):
    diccionario = {}
    for letter in String:
        if letter in diccionario:
            diccionario[letter] += 1;
        else:
            diccionario[letter] = 1
    diccionario = dict(sorted(diccionario.items(), key=lambda item: item[1], reverse=False))

    nodos = [Node(char,freq, 0) for char, freq in diccionario.items()]

    merged = None

    while (len(nodos) > 1):
        left = nodos.pop(0)
        right = nodos.pop(0)

        merged = Node(None, left.freq + right.freq, max(left.height, right.height) + 1)
        merged.left = left
        merged.right = right
        nodos.append(merged)

        nodos = sorted(nodos, key= lambda node: node.freq)

    return merged.height


if _name_ == "_main_":
    string = "Vaya pedazo de tetas tiene Helena-exclamó mi estimado. En Polonia se va a liar Diego con una rusa guarra y que ganas de ir a la playa"
    print(Huffman(string))