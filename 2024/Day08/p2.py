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
        dr, dc = (a[0]-b[0], a[1]-b[1])

        cur_r, cur_c = a
        while 0 <= cur_r < R and 0 <= cur_c < C:
            nodes.add((cur_r, cur_c))
            cur_r += dr
            cur_c += dc
        
        cur_r, cur_c = b
        while 0 <= cur_r < R and 0 <= cur_c < C:
            nodes.add((cur_r, cur_c))
            cur_r -= dr
            cur_c -= dc

print(len(nodes))