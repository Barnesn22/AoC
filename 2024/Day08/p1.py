from collections import defaultdict
from itertools import combinations

with open('Day08\input.txt') as f:
    G = []
    antennas = defaultdict(set)
    for r, line in enumerate(f.readlines()):
        for c, char in enumerate(line.strip()):
            if char != '.':
                antennas[char].add((r,c))
        G.append(line.strip())
    
    R = len(G)
    C = len(G[0])

ans = 0
nodes = set()
for char in antennas:
    for a, b in combinations(antennas[char], 2):
        antinodes = [(2*a[0]-b[0], 2*a[1]-b[1]), (2*b[0]-a[0], 2*b[1]-a[1])]
        for (r,c) in antinodes:
            if 0 <= r < R and 0 <= c < C:
                nodes.add((r,c))

print(len(nodes))