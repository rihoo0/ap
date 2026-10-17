from solve import *

input_source = open("test.txt", 'r', newline = '')

first_line = input_source.readline().split()
num_lines  = int(first_line[0])
voltage    = int(first_line[1])
N          = int(first_line[2])

input_list = []
for j in range(num_lines):
    charger_data = input_source.readline().strip()

    # Para simplificar el ejercicio, no hay ningún cargador duplicado
    assert charger_data not in input_list

    input_list.append(charger_data)

num_solutions = solve(input_list, voltage, N)
print(num_solutions, "solutions")
