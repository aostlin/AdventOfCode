def parse_input(file_path):
    arrays = []
    with open(file_path, 'r') as file:
        for line in file:
            arrays.append(line.replace('\n', ''))

    warehouse = {}
    for row_idx, row in enumerate(arrays):
        for col_idx, col in enumerate(row):
            warehouse.update({(col_idx, row_idx) : col})

    return warehouse


def get_neighbors(x, y):
    return [(x+1, y), (x-1, y), (x, y+1), (x, y-1), (x+1, y+1), (x-1, y+1), (x+1, y-1), (x-1, y-1)]


def task1(warehouse):
    forklift_access = 0
    for position, type in warehouse.items():
        if type == '.':
            continue
        else:
            count = 0
            for neighbor in get_neighbors(position[0], position[1]):
                try:
                    if warehouse[neighbor] == '@':
                        count += 1
                except:
                    continue
            if count < 4:
                forklift_access += 1
    return forklift_access


def remove_rolls(warehouse):
    removeable = []
    for position, type in warehouse.items():
        if type == '.':
            continue
        else:
            count = 0
            for neighbor in get_neighbors(position[0], position[1]):
                try:
                    if warehouse[neighbor] == '@':
                        count += 1
                except:
                    continue
            if count < 4:
                removeable.append(position)
    return removeable


def task2(warehouse):
    removed_rolls = 0
    removed_size = 999
    while removed_size > 0:
        removeable = remove_rolls(warehouse)
        for removed in removeable:
            warehouse[removed] = '.'
        removed_size = len(removeable)
        removed_rolls += removed_size
    return removed_rolls
    
    

if __name__ == "__main__":

    warehouse = parse_input('./input.dat')

    print(task2(warehouse))

    

