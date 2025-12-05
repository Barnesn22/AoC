from collections import defaultdict
from itertools import combinations


with open('Day23\input.txt') as f:
    G = defaultdict(set)
    nodes = set()
    for line in f.readlines():
        a, b = line.strip().split('-')
        G[a].add(b)
        G[b].add(a)
        nodes.add(a)
        nodes.add(b)

ans = 0
for combo in combinations(nodes, 3):
    connected = True
    for node1 in combo:
        for node2 in combo:
            if node1 == node2:
                continue

            if node2 not in G[node1]:
                connected = False
                break
        if not connected:
            break
    
    if connected:
        t_in = False
        for node in combo:
            if node[0] == 't':
                t_in = True
                break
        
        if t_in:
            ans += 1

print(ans)
