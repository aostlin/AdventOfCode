def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line.replace('\n', '').split())
    return array

def parse_input_task2(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line.replace('\n', ''))
    return array

def task1(array):
    no_of_operations = len(array[0])
    output = 0
    for idx in range(no_of_operations):
        if array[4][idx] == '+':
            output += (int(array[0][idx]) + int(array[1][idx]) + int(array[2][idx]) + int(array[3][idx]))
        else:
            output += (int(array[0][idx]) * int(array[1][idx]) * int(array[2][idx]) * int(array[3][idx]))
    return output


def task2(array):
    master_sum = 0
    operations = [x for x in list(array.pop()) if x != ' ']
    current_op = operations.pop(0)
    internal_result = 0 if current_op == '+' else 1
    for pos in zip(*array):
        digit = ''
        for x in pos:
            digit += x if x != ' ' else ''
        
        if digit == '':
            master_sum += internal_result
            current_op = operations.pop(0)
            internal_result = 0 if current_op == '+' else 1

        else:
            if current_op == '+':
                internal_result += int(digit)
            else:
                internal_result *= int(digit)

    return master_sum + internal_result

if __name__ == "__main__":

    array = parse_input_task2('./input.dat')

    print(task2(array))