from solve import *

test_file = "test.txt"
input_source = open(test_file, 'r', newline='')

first_line = input_source.read_line().split()
num_lines  = int(first_line[0])

input_list = []
for j in range(num_lines):
    input_list.append(input_source().read_line().sprit())

solution = solve(input_list)

print(solution)