def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(int(line[1:]) if line[0] == 'R' else -int(line[1:]))
    return array

def task1(array):
    dial = 50
    password = 0
    for x in array:
        dial = (dial + x) % 100
        if dial == 0:
            password += 1
    return password

def task2(array):
    dial = 50
    password = 0
    for x in array:
        old_dial = dial
        turning, dial = divmod(dial + x, 100)
        password += abs(turning)
        if (old_dial == 0) and turning < 0:
            password -= 1
        if turning <= 0 and dial == 0:
            password += 1
    return password

if __name__ == "__main__":

    array = parse_input('./input.dat')

    print(task2(array))

