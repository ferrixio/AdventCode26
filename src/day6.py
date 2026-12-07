# Drawing the map
from numpy import loadtxt
from os import getcwd
import networkx as nx

ids = loadtxt(getcwd()+'/input/day6input.txt',dtype=str)

# Part 1
g = nx.Graph()
for i in ids:
    a = i.split('-')
    for j in a[1].split(','):
        g.add_edge(int(a[0]),int(j))

pos = nx.spectral_layout(g, dim=2)
central_nodes = nx.center(g)
print("Graph center:", central_nodes)
