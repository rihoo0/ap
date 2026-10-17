from solve import *

input_source = open("test.txt", 'r', newline = '')

first_line = input_source.readline().split()
num_items  = int(first_line[0])
capacity   = int(first_line[1])

input_list = []
for j in range(num_items):
    input_list.append(input_source.readline().strip())

best_value, solution = solve(capacity, input_list)

# VPL output

solution.sort()
print(f"{solution} {best_value}")
