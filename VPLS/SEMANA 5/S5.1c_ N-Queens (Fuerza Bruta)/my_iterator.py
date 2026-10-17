# 1. Copia aqui tu solución del primer ejercicio de esta semana

def next_number(digits, base):
    next_digits = digits.copy()
    
    for i in range(len(digits) - 1, -1, -1):
        next_digits[i] += 1
        if  next_digits[i] == base:
            next_digits[i] = 0
        else:
            break
    return next_digits

    
# ----------------------------------------------------------

class My_Iterator:

    def __init__(self, num_digits, base):
        # 2.1 Añade código aqui
        self.__num_digits = num_digits * [0]
        self.__base = base

    def next(self):
        # 2.2 Añade código aqui
        for i in range(self.__base ** len(self.__num_digits)):
            yield self.__num_digits
            self.__num_digits = nex_number(self.__num_digits, self.__base)
        
        
        # Cuando no quedan valores simplemente retornamos
        return
