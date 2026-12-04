from collections import defaultdict, Counter

def parse_input(file_path):
    with open(file_path, 'r') as file:
        line = file.readline()
    return line

def create_pattern_dict():
    pattern = [x for x in 'roygbv']
    tmp_dict = defaultdict()
    pattern_dict = defaultdict()

    while pattern:
        x = pattern.pop(0)
        for idx, color in enumerate(pattern):
            tmp_dict[x+color] = idx + 1

    for k, v in tmp_dict.items():
        pattern_dict[k[1] + k[0]] = 6 - v

    for x in 'roygbv':
        pattern_dict[x + x] = 6
        
    return {**tmp_dict, **pattern_dict}

def compute_distance(pattern):
    present = 'r'
    distance = 0
    while pattern:
        next = pattern.pop(0)
        distance += pattern_dict[present + next]
        present = next
    return distance

if __name__ == "__main__":

    pattern_dict = create_pattern_dict()
    input_string = parse_input('./input.dat')

    # Part 1
    pattern = [x for x in input_string]
    print(compute_distance(pattern))

    # Part 2
    count = Counter(input_string)
    new_pattern = ""
    for x in 'rvbgyo':
        new_pattern += x*count[x]
    print(compute_distance([x for x in new_pattern]))
