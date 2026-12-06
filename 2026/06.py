import networkx as nx

with open('06.txt') as f:
    data = [x.split('-') for x in f.read().splitlines()]

G = nx.Graph()

for node, neighbours in data:
    G.add_edges_from((node, neighbour) for neighbour in neighbours.split(','))

eccentricity = nx.eccentricity(G)
center = min(eccentricity, key=eccentricity.get)
print('Part 1:', center)

# Part 2 from visualization in desmos
# Solve by running BFS from two adjacent corners to reconstruct the grid coordinates
# Use lights 1, 2, 3 to determine correct orientation