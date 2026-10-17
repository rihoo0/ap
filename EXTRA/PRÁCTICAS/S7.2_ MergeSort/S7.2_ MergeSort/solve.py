def solve(items):
    """
    Sort the given list of items in ascending order
    """

    def merge(left, mid, right):
        # solve it here!
        iz = items[left:mid + 1]
        de = items[mid + 1:right + 1]
        des_i = 0
        des_d = 0
        des = left
        while des_i < len(iz) and des_d < len(de):
            if iz[des_i] < de[des_d]:
                items[des] = iz[des_i]
                des_i += 1
                des += 1
            else:
                items[des] = de[des_d]
                des_d += 1
                des+= 1
        
        while des_i < len(iz):
            items[des] = iz[des_i]
            des_i += 1
            des += 1         
        
        while des_d < len(de):
            items[des] = de[des_d]
            des_d += 1
            des += 1              
    
    def merge_sort(left, right):
        if left < right:
            mid = (left + right) // 2
            #Parte izquierda
            merge_sort(left, mid)
            #Parte derecha
            merge_sort(mid + 1, right)
            #return
            merge(left, mid, right)
    
    merge_sort (0, len(items)-1)
    return items