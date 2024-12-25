import numpy as np

def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line.replace('\n', ''))

    line_array = []
    block_array = []
    for line in array:
        if line == '':
            block_array.append(line_array)
            line_array = []
            continue
        line_array.append(line)
    block_array.append(line_array)
    return block_array


def task1(block_array):

    lock_matrices, key_matrices = convert_to_matrices(block_array)

    fit = 0
    for lock_matrix in lock_matrices:
        for key_matrix in key_matrices:
            summed_matrix = lock_matrix + key_matrix
            if summed_matrix[np.where(summed_matrix > 1)].size == 0:
                fit += 1
    return fit


def convert_to_matrices(block_array):
    matrices = []
    for block in block_array:
        rows = []
        for row in block:
            rows.append(convert_to_ints(row))
        matrices.append(np.array(rows))

    lock_matrices = []
    key_matrices = []
    for matrix in matrices:
        if all(matrix[0,:] == np.ones((5,), dtype=int)):
            lock_matrices.append(matrix)
        else:
            key_matrices.append(matrix)
    return lock_matrices, key_matrices


def convert_to_ints(line):
    return [1 if x == '#' else 0 for x in line]

if __name__ == "__main__":

    block_array = parse_input('./input.dat')

    print(task1(block_array))