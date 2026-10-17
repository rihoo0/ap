import random
from partition import *


# Programa aqui el algoritmo de Quick Sort. Utiliza este VPL para programar
# una versión eligiendo privote fijo y otra con pivote aleatorio.

def quick_sort(items, left, right):   #Esta hecho para hacerse modo random
    #pivot = 0      #Esto sería asi para modo 0, comentar pivot abajo
    #left += 1      #Esto sería asi para modo 0, comentar pivot abajo
    if (left < right):
        pivot = random.randint(left, right)
        pivot_index = partition(items, left, right, pivot)
        quick_sort(items, left, pivot_index - 1)
        quick_sort(items, pivot_index + 1, right)
    return    
