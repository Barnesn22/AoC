from collections import defaultdict, deque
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

def bron_kerbosch(R, P, X, graph, cliques):
    if not P and not X:
        cliques.append(R)
    for v in P:
        v = P.pop()
        bron_kerbosch(R.union({v}), P.intersection(graph[v]), X.intersection(graph[v]), graph, cliques)
        X.add(v)

cliques = []
bron_kerbosch(set(), set(G.keys()), set(), G, cliques)
ans = max(cliques, key=len)
print(','.join(sorted(list(ans))))