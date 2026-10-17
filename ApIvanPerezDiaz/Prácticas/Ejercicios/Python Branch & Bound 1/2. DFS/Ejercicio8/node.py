from collections import namedtuple

Item = namedtuple("Item", ['index', 'value', 'weight'])

class Node:
    def __init__(self, index, taken, value, room):
        self.index = index  # Nivel dentro del árbol
        self.taken = taken  # Lista de objetos escogidos
        self.value = value  # Valor actual
        self.room = room    # Capacidad actual
        return

    def estimate(self, items):  # items es cada Item inicializado
        bound = 0
        for nvl in range(self.index, len(items)):
            bound += items[nvl].value
        bound += self.value
        return bound