import math
import networkx as nx


def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line.replace('\n', ''))

    return [(int(line.split(',')[0]), int(line.split(',')[1]), int(line.split(',')[2])) for line in array]


def distance(p1, p2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2 + (p1[2]-p2[2])**2)


def create_graph(distancies):
    G = nx.Graph()
    for dist in distancies:
        G.add_edge(dist[0], dist[1])
    return G


def task1(array):
    cutoff = 1000
    distancies = []
    for idx, p1 in enumerate(array):
        for p2 in array[idx+1:]:
            distancies.append((p1, p2, distance(p1, p2)))
    array_for_graph = sorted(distancies, key=lambda x: x[2])[:cutoff]
    G = create_graph(array_for_graph)
    mult = 1
    for c in sorted(nx.connected_components(G), key=len, reverse=True)[:3]:
        mult *= len(c)
    return mult


def task2(array):
    cutoff = 1000
    nr_nodes = 1000
    distancies = []
    for idx, p1 in enumerate(array):
        for p2 in array[idx+1:]:
            distancies.append((p1, p2, distance(p1, p2)))
    array_for_graph = sorted(distancies, key=lambda x: x[2])[:cutoff]
    G = create_graph(array_for_graph)
    for new_edge in sorted(distancies, key=lambda x: x[2])[cutoff+1:]:
        G.add_edge(new_edge[0], new_edge[1])
        if nx.is_connected(G) and G.number_of_nodes() == nr_nodes:
            return new_edge[0][0]*new_edge[1][0]
    return


if __name__ == "__main__":

    array = parse_input('./input.dat')

    print(task2(array))


