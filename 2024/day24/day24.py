from collections import defaultdict

def parse_input(file_path):
    array = []
    wire_values = defaultdict(int)
    gates = {}
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line.replace('\n', ''))
    for line in array:
        if ':' in line:
            wire_values[line.split(':')[0]] = int(line.split(':')[1].replace(' ', ''))
        if '->' in line:
            input1, operator, input2, output = line.split()[0], line.split()[1], line.split()[2], line.split()[4]
            gates.update({output: (input1, input2, operator)})
    return wire_values, gates


def task1(wire_values, gates):

    z_wires = [x for x in gates.keys() if x[0] == "z"]

    while any([z not in wire_values for z in z_wires]):
        for output in gates.keys():
            if output not in wire_values.keys():
                value1, value2, operator = gates[output]
                if (value1 in wire_values.keys()) and (value2 in wire_values.keys()):
                    wire_values[output] = get_gate_value(wire_values[value1], wire_values[value2], operator)

    return get_decimal_number(z_wires, wire_values)


def get_gate_value(value1, value2, operator):
    if operator == "AND":
        output = 1 if value1 == 1 and value2 == 1 else 0
    elif operator == "OR":
        output = 1 if value1 == 1 or value2 == 1 else 0
    else:
        output = 1 if value1 != value2 else 0
    return output


def get_decimal_number(z_wires, wire_values):
    output_string = ''
    for z in sorted(z_wires)[::-1]:
        output_string += str(wire_values[z])
    return int(output_string, 2)

if __name__ == "__main__":

    wire_values, gates = parse_input('./input.dat')

    print(task1(wire_values, gates))

