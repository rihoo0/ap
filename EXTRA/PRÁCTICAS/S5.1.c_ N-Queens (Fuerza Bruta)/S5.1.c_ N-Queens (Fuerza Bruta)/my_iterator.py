def next_number(digits, base):
    """
    :param digits: list containing all the digits of a number 
                   in the given base
    :param base: numeric base of the number
    :return: list representing the next value of the number

     Example: digits = [0, 1, 0, 1]   number 5
                base = 2

              returns [0, 1, 1, 0]    number 6
    """

    next_digits = digits.copy()

    # Añade tu código aqui
    # ...
    #Creamos un desplazador para movernos por el array
    desplazador = len(digits) - 1
    next_digits[desplazador] += 1
    
    while next_digits[desplazador] == base:
        next_digits[desplazador] = 0
        desplazador -= 1
        if desplazador < 0:
            break
        next_digits[desplazador] += 1

    return next_digits
    
# ----------------------------------------------------------

class My_Iterator:

    def __init__(self, num_digits, base):
        # 2.1 Añade código aqui
        # ...
        self.num_digits = num_digits
        self.base = base
        self.current = [0] * num_digits

    def next(self):
        # 2.2 Añade código aqui
        # ...
        yield self.current
        contador = 0
        while contador < (self.base ** self.num_digits) - 1:
            self.current = next_number(self.current, self.base)
            yield self.current
            contador += 1
        
        # Cuando no quedan valores simplemente retornamos
        return 