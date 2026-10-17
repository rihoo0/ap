class My_Iterator:

    def __init__(self, num_digits, domains):
        self.num_digits = num_digits
        self.domains = domains

    def next(self):
        for solution in self.generator(0, []):
            yield solution

    def generator(self, index, current_solution):
        if index == self.num_digits:
            yield current_solution
        else:
            for value in self.domains[index]:
                for current in self.generator(index + 1, current_solution + [value]):
                    yield current
