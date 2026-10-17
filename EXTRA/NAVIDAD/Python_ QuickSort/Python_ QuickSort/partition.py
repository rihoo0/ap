# Copia aqui tu solución del VPL Partition

def partition(vector, left, right, pivot):
   """
   :param vector: numpy vector containing integer numbers
   :param left: left index of our s ubarray
   :param right: right index of our subarray
   :param pivot: index to the pivot element
   :return: index to the pivot on its definitive position
   """
   
   vector[left], vector[pivot] = vector[pivot], vector[left]
   while left <= right:
       if vector[left] <= vector[pivot]:
           left += 1
       elif vector[right] >= vector[pivot]:
           right -= 1
       else:
           vector[left], vector[right] = vector[right], vector[left]
   variable = vector[pivot]
   vector[pivot] = vector[right]
   vector[right] = variable
   return right
