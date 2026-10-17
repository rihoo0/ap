def next_number(current_pos, digits):
    next_comb_idx = [digits[i].index(current_pos[i]) for i in range(len(digits))]

    next_comb_idx[-1] = (next_comb_idx[-1] + 1) % len(digits[-1])

    for i in range(len(next_comb_idx) - 1, 0, -1):
        if next_comb_idx[i] != 0:
            break
        next_comb_idx[i-1] = (next_comb_idx[i-1] + 1) % len(digits[i-1])

    return tuple(digits[i][next_comb_idx[i]] for i in range(len(digits)))


# ----------------------------------------------------------

class My_Iterator:

    def __init__(self, digit_list):
        self.current_pos = tuple(dig[0] for dig in digit_list)
        self.digit_list = digit_list
        self.last_pos = tuple(dig[len(dig) - 1] for dig in digit_list)

    def next(self):
        while self.current_pos != self.last_pos:
            comb = self.current_pos
            self.current_pos = next_number(self.current_pos, self.digit_list)
            yield comb

        yield self.current_pos

        # Cuando no quedan valores simplemente retornamos
        return


obj = My_Iterator([[6, 2], [7, 3, 1], [9, 2]])
for c in obj.next():
     print(c)