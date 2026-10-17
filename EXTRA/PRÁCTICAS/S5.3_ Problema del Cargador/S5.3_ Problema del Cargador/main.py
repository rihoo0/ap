from solve import *

test_file = "test.txt"
input_source = open(test_file, 'r', newline = '')

first_line = input_source.readline().split()
num_lines  = int(first_line[0])
voltage    = int(first_line[1])

input_list = []
for j in range(num_lines):
    input_list.append(input_source.readline().strip())

try:
    solutions_list = solve(input_list, voltage)

    # VPL output

    for sublist in solutions_list:
        print(sublist)

    print(len (solutions_list), "solutions")

except:
    print ("wrong code; exception raised")
    print ("wrong code; exception raised")
