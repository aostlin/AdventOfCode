from textwrap import wrap

def parse_input(file_path):
    with open(file_path, 'r') as file:
        line = file.read()
    return line.split(',')


def duplicated(idx):
    len_idx = len(idx)
    if len_idx % 2 == 0:
        if idx[:int(len_idx/2)] == idx[int(len_idx/2):]:
            return int(idx)
    return 0
        

def multiple_duplications(idx):
    len_idx = len(idx)
    for div in range(1, len_idx):
        splits = wrap(idx, div)
        first = splits[0]
        if all(s == first for s in splits):
            return int(idx)
    return 0


def task1(array):
    sum_up = 0
    for id_range in array:
        start, stop = id_range.split('-')[0], id_range.split('-')[1]
        for idx in range(int(start), int(stop)+1):
            sum_up += duplicated(str(idx))
    return sum_up


def task2(array):
    sum_up = 0
    for id_range in array:
        start, stop = id_range.split('-')[0], id_range.split('-')[1]
        for idx in range(int(start), int(stop)+1):
            sum_up += multiple_duplications(str(idx))
    return sum_up

if __name__ == "__main__":

    array = parse_input('./input.dat')

    print(task2(array))

