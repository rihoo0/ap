# Copia aqui tu solución de los dos primeros ejercicios
# de esta semana

def next_number(digits, base):
    next_digits = digits[:]  # Copia la lista original
    index = len(next_digits) - 1

    while index >= 0:
        next_digits[index] += 1
        if next_digits[index] == base:
            next_digits[index] = 0
            index -= 1
        else:
            break

    return next_digits

# ----------------------------------------------------------

class My_Iterator:

    def __init__(self, num_digits, base):
        self.num_digits = num_digits
        self.base = base
        self.counter = 0
        self.longitud = base ** num_digits

    def next(self):
        lista = [self.counter] * self.num_digits
        yield lista
        while self.counter < self.longitud - 1:
            lista = next_number(lista, self.base)
            self.counter += 1
            yield lista
        return
