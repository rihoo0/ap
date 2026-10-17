from collections import namedtuple
from node import *

first_line = input().split()
item_count = int(first_line[0])
capacity = int(first_line[1])

items = []
for i in range(1, item_count + 1):
    line = input()
    parts = line.split()
    items.append(Item(i - 1, int(parts[0]), int(parts[1])))

node1 = Node(1, [0], 0, capacity)
node2 = Node(2, [1], items[1].value, capacity - items[1].weight)
node3 = Node(3, [2], items[2].value, capacity - items[2].weight)

print("Node 1: " + "Index: " + str(node1.index) + " || Room: " +
      str(node1.room) + " || Taken: " + str(node1.taken) + " || Value: " +
      str(node1.value) + " || Estimate: " + str(node1.estimate(items)))
print("Node 2: " + "Index: " + str(node2.index) + " || Room: " +
      str(node2.room) + " || Taken: " + str(node2.taken) + " || Value: " +
      str(node2.value) + " || Estimate: " + str(node2.estimate(items)))
print("Node 3: " + "Index: " + str(node3.index) + " || Room: " +
      str(node3.room) + " || Taken: " + str(node3.taken) + " || Value: " +
      str(node3.value) + " || Estimate: " + str(node3.estimate(items)))