def parse_input(file_path):
    arrays = []
    with open(file_path, 'r') as file:
        for line in file:
            arrays.append(line.replace('\n', ''))
    width = len(arrays[0])
    depth = len(arrays)

    manifold = {}
    for row_idx, row in enumerate(arrays):
        for col_idx, col in enumerate(row):
            manifold.update({(col_idx, row_idx) : col})

    return manifold, width, depth


def find_start(manifold):
    for key, value in manifold.items():
        if value == 'S':
            return key
    return None


def count_beam_splits(manifold):
    splits = 0
    for key, value in manifold.items():
        if value == '^':
            splits += 1 if manifold[(key[0], key[1] - 1)] == '|' else 0
    return splits


def task1(manifold, width, depth):
    for y in range(1, depth):
        for x in range(width):
            if manifold[(x, y-1)] == 'S' and manifold[(x, y)] == '.':
                manifold.update({(x, y) : '|'})
            if manifold[(x, y-1)] == '|' and manifold[(x, y)] == '.':
                manifold.update({(x, y) : '|'})
            if manifold[(x, y-1)] == '|' and manifold[(x, y)] == '^':
                manifold.update({(x-1, y) : '|'})
                manifold.update({(x+1, y) : '|'})
    
    return count_beam_splits(manifold)
    

if __name__ == "__main__":
    manifold, width, depth = parse_input('./input.dat')

    print(task1(manifold))

    

