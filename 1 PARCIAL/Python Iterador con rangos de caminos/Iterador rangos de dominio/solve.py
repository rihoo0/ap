class My_Iterator:

    def __init__(self, num_digits, min_domain, max_domain):
        self.num_digits = num_digits
        self.min_domain = min_domain
        self.max_domain = max_domain

    def next(self):
        for solution in self.generator(0, []):
            yield solution

    def generator(self, index, current_solution):
        if index == self.num_digits:
            yield current_solution
        else:
            for i in range(self.min_domain[index], self.max_domain[index] + 1):
                for current in self.generator(index + 1, current_solution + [i]):
                    yield current
