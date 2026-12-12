def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            parsed_line = line[:-1].split()
            op = parsed_line[3]
            val = int(parsed_line[4]) if op == '+' else int(parsed_line[2])
            if len(parsed_line) > 5:
                ineq = parsed_line[7]
                limit = int(parsed_line[8])
            else:
                ineq = None
                limit = None
            array.append((op, val, ineq, limit))
    return array


def loop_through_program(input, array):
    for instruction in array:
        if instruction[2]:
            if (instruction[2] == '>' and input > instruction[3]) or (instruction[2] == '<' and input < instruction[3]):
                if instruction[0] == '+':
                    input += instruction[1]
                else:
                    input = instruction[1] - input
        else:
            if instruction[0] == '+':
                input += instruction[1]
            else:
                input = instruction[1] - input
    return input


if __name__ == "__main__":

    array = parse_input('./input.dat')
    print(loop_through_program(2026,array))