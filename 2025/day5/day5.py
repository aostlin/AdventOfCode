def parse_input(file_path):
    ranges = []
    ids = []
    with open(file_path, 'r') as file:
        for line in file:
            if line.replace('\n', '') == '':
                continue
            elif '-' in line:
                ranges.append(line.replace('\n', ''))
            else:
                ids.append(int(line.replace('\n', '')))
    return ranges, ids

def task1(ranges, ids):
    fresh_id = 0
    for idx in ids:
        for id_range in ranges:
            if (idx >= int(id_range.split('-')[0])) and (idx <= int(id_range.split('-')[1])):
                fresh_id += 1
                break
    return fresh_id


def merge_ranges(range_1, range_2):
    if ((range_2[0] <= range_1[0] <= range_2[1]) or (range_2[0] <= range_1[1] <= range_2[1])) or ((range_1[0] <= range_2[0] <= range_1[1]) or (range_1[0] <= range_2[1] <= range_1[1])):
        return min([range_1[0], range_1[1], range_2[0], range_2[1]]), max([range_1[0], range_1[1], range_2[0], range_2[1]])
    else:
        return None

def task2(ranges):
    non_overlap_ranges = [(int(idx.split('-')[0]), int(idx.split('-')[1])) for idx in ranges]
    unique_ranges = []
    while len(non_overlap_ranges)>0:
        id_range1 = non_overlap_ranges.pop(0)
        count = 0
        for id_range2 in non_overlap_ranges:
            if id_range1 != id_range2:
                if merge_ranges(id_range1, id_range2):
                    non_overlap_ranges.remove(id_range2)
                    non_overlap_ranges.append(merge_ranges(id_range1, id_range2))
                    count += 1
                    break
        if count == 0:
            unique_ranges.append(id_range1)

    sum_up = 0
    for element in set(unique_ranges):
        sum_up += element[1] - element[0] + 1
    return sum_up
    

if __name__ == "__main__":

    ranges, ids = parse_input('./input.dat')

    print(task2(ranges))
    

