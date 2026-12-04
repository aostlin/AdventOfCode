def parse_input(file_path):
    arrays = []
    with open(file_path, 'r') as file:
        for line in file:
            arrays.append(line.replace('\n', ''))

    trees = []
    for row_idx, row in enumerate(arrays):
        for col_idx, col in enumerate(row):
            if col == "#":
                trees.append((col_idx, row_idx))

    return trees


def are_squares(tree, possible_right_uppers, trees):
    count = 0
    for x in possible_right_uppers:
        side = x[0] - tree[0]
        assert side > 0
        if (tree[0], tree[1] + side) in trees and (tree[0] + side, tree[1] + side) in trees:
            count += 1
    return count

def count_squares(trees):
    count = 0
    for tree in trees:
        possible_right_uppers = [x for x in trees if x[1] == tree[1] and tree[0] < x[0]]
        count += are_squares(tree, possible_right_uppers, trees)
    return count


def are_rotated_squares(tree, possible_right_uppers, trees):
    squares = []
    for second_tree in possible_right_uppers:
        dx = second_tree[0] - tree[0]
        dy = second_tree[1] - tree[1]
        assert dx >= 0
        assert dy >= 0
        third_tree = (second_tree[0] - dy, second_tree[1] + dx)
        fourth_tree = (tree[0] - dy, tree[1] + dx)
        if third_tree in trees and fourth_tree in trees:
            squares.append(sorted([tree, second_tree, third_tree, fourth_tree]))
    return squares


def count_rotated_squares(trees):
    squares = []
    for tree in trees:
        possible_right_uppers = [x for x in trees if tree[0] <= x[0] and tree[1] <= x[1] and tree != x]
        squares.extend(are_rotated_squares(tree, possible_right_uppers, trees))
    return len(set(["_".join([str(y[0]) + "_" + str(y[1]) for y in x]) for x in squares]))
   

if __name__ == "__main__":

    trees = parse_input('./input.dat')

    print(count_rotated_squares(trees))