from collections import Counter

def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line[:-1])
    return array

if __name__ == "__main__":

    array = parse_input('./input.dat')

    c = Counter(array)

    # 3 most common
    mult = 1
    for x in c.most_common(3):
        mult *= int(x[0]) 
    print(mult)

    # 3 least common
    mult = 1
    for x in c.most_common()[-3:]:
        mult *= int(x[0]) 
    print(mult)
