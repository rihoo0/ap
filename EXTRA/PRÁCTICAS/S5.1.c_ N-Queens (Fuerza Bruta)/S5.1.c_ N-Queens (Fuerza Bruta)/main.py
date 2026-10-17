from solve import *

#first_line = input().split()
#num_queens = int(first_line[0])

solutions_list = solve(5)

for solution in solutions_list:
    print(solution)