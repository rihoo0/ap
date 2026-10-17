from collections import namedtuple

Item = namedtuple("Item", ['index', 'value', 'weight'])

class Node:
    def __init__(self, index, taken, value, room):
        self.index = index
        self.taken = taken
        self.value = value
        self.room = room
        return

    def estimate(self, items):
        bound = 0
        for nvl in range(self.index, len(items)):
            bound += items[nvl].value
        bound += self.value
        return bound