import networkx as nx
import matplotlib.pyplot as plt

def parse_input(file_path):
    array = []
    with open(file_path, 'r') as file:
        for line in file:
            array.append(line.replace('\n', '').split(':'))

    dictionary = {}
    for line in array:
        dictionary.update({line[0] : line[1].split()})
    return dictionary

def create_graph(dictionary):
    G = nx.DiGraph()
    for key in dictionary:
        for node in dictionary[key]:
            G.add_edge(key, node)
    return G

def task1(dictionary):
    G = create_graph(dictionary)
    paths = nx.all_simple_paths(G, source='you', target='out')
    nr_paths = 0
    for _ in paths:
        nr_paths += 1
    return nr_paths

if __name__ == "__main__":

    dictionary = parse_input('./input.dat')

    print(task1(dictionary))

