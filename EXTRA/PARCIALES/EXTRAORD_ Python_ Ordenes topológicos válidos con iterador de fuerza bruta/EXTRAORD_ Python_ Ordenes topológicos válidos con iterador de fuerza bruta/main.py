from solve import *

input_source = open("test.txt", 'r', newline = '')

first_line = input_source.readline().split()
num_edges  = int(first_line[0])

input_list = []
for j in range(num_edges):
    input_list.append(input_source.readline().strip())

num_solutions, solutions_list = solve(input_list)

# VPL output
solutions_list.sort()

for sublist in solutions_list:
    print(sublist)

print(len (solutions_list), "solutions")
