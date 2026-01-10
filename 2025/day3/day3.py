from itertools import combinations

def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(list(line.replace('\n', '')))
    return array

def task1(array):
    sum_up = 0
    for line in array:
        first_digit = max(line[:-1])
        first_digit_index = line.index(first_digit)
        second_digit = max(line[first_digit_index+1:])
        max_number = 10*int(first_digit) + int(second_digit)
        sum_up += max_number
    return sum_up


def task2_inefficient(array):
    sum_up = 0
    for idx, line in enumerate(array):
        if idx % 10 == 0:
            print(idx)
        combos = combinations(line, 12)
        joltage = ''
        for digit in max(combos):
            joltage += digit
        sum_up += int(joltage)
    return sum_up


def find_max_digit(line, length):
    max_digit = max(line[:-length]) if length != 0 else max(line)
    max_digit_index = line.index(max_digit) + 1
    return max_digit, line[max_digit_index:]

def task2(array):
    sum_up = 0
    for line in array:
        length = 11
        digit = ''
        while length >= 0:
            max_digit, new_line = find_max_digit(line, length)
            digit += max_digit
            length -= 1
            line = new_line
        sum_up += int(digit)
    return sum_up


if __name__ == "__main__":

    array = parse_input('./input.dat')

    print(task2(array))

