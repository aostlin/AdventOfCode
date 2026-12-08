import re
from math import ceil
from itertools import product

def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line[:-1])
    return array

def is_repetative(trial, full):
    reps = ceil(len(full) / len(trial))
    if re.fullmatch(full.replace('?', '.'), (trial * reps)[:len(full)]) is None:
        return False
    return True


def catch_simple_cases(full):
    unknowns = [x for x in full if x == '?']
    knowns = [x for x in full if x != '?' ]
    return (len(unknowns) == len(full)) or (len(knowns) == 1)


def find_minimal_substring(full):
    colors = 'roygbv'
    for idx in range(len(full)):
        substring = full[:idx+1]
        number_unknown = len([x for x in substring if x == '?'])
        if number_unknown == 0:
            if is_repetative(substring, full):
                return substring
        else:
            combos = product(colors, repeat=number_unknown)
            for combo in combos:
                substring_with_rep = substring
                for letter in combo:
                    substring_with_rep = substring_with_rep.replace('?', letter, 1)
                if is_repetative(substring_with_rep, full):
                    return substring_with_rep



if __name__ == "__main__":

    inputs = parse_input('./input.dat')

    count = 0
    for line in inputs:
        if catch_simple_cases(line):
            count += 1
        else:
            count += len(find_minimal_substring(line))

    print(count)