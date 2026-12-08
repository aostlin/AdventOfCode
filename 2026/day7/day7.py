import sys

def parse_input(file_path):
    is_at_dict = dict()
    between_dict = dict()
    from_dict = dict()
    with open(file_path, 'r') as file:
        for line in file:
            if 'between' in line:
                pos = line.split()[0]
                first_pos = line.split()[3]
                second_pos = line.split()[5]
                between_dict[pos] = (first_pos, second_pos)
            elif 'from' in line:
                pos = line.split()[0]
                x, y = line.split()[2].split(',')[0], line.split()[2].split(',')[1]
                from_pos = line.split()[4]
                from_dict[pos] = (int(x),int(y),from_pos)
            else:
                pos = line.split()[0]
                x, y = line.split()[3].split(',')[0], line.split()[3].split(',')[1]
                is_at_dict[pos] = (int(x),int(y))
    return is_at_dict, between_dict, from_dict


def find_between_coord(pos1, pos2):
    x1, y1 = pos1[0], pos1[1]
    x2, y2 = pos2[0], pos2[1]
    max_x, min_x = max(x1, x2), min(x1, x2)
    max_y, min_y = max(y1, y2), min(y1, y2)
    return min_x + (max_x - min_x)/2, min_y + (max_y - min_y)/2 



def get_position(pos, is_at_dict, between_dict, from_dict):
    if pos in is_at_dict:
        print('1')
        return is_at_dict[pos]
    elif pos in from_dict:
        print('2')
        x, y, from_pos = from_dict[pos]
        from_x, from_y = get_position(from_pos, is_at_dict, between_dict, from_dict)
        return from_x + x, from_y + y
    elif pos in between_dict:
        print('3')
        pos1, pos2 = between_dict[pos]
        return find_between_coord(get_position(pos1, is_at_dict, between_dict, from_dict), get_position(pos2, is_at_dict, between_dict, from_dict))
    else:
        sys.exit('Something went wrong')


if __name__ == "__main__":

    is_at_dict, between_dict, from_dict = parse_input('./input.dat')
    print(get_position('SHOVEL', is_at_dict, between_dict, from_dict))