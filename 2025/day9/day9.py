from itertools import combinations

def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line.replace('\n', ''))
    return [(int(x.split(',')[0]), int(x.split(',')[1])) for x in array]

def compute_rectangle_area(t1, t2):
    return (max([t1[0], t2[0]]) - min([t1[0], t2[0]]) + 1) * (max([t1[1], t2[1]]) - min([t1[1], t2[1]]) + 1)

def task1(array):
    max_area = 0
    for idx, t1 in enumerate(array):
        for t2 in array[idx+1:]:
            area = compute_rectangle_area(t1, t2)
            max_area = area if area > max_area else max_area
    return max_area

if __name__ == "__main__":

    array = parse_input('./input.dat')

    print(task1(array))

