from collections import deque
from typing import Generator, Any

with open('Day12\input.txt') as f:
    G = {}
    R = 0
    C = 0
    for r, line in enumerate(f.readlines()):
        R += 1
        for c, char in enumerate(line.strip()):
            if R == 1:
                C += 1
            G[(r,c)] = char
ans = 0
visited = set()

def get_neighbors(node: tuple) -> Generator[tuple, Any, None]:
    sr, sc = node
    for dr, dc in [(0,1), (0,-1), (-1, 0), (1, 0)]:
        rr = dr + sr
        cc = dc + sc
        yield (rr, cc)

def bfs(start):
    plant = G[start]
    region = set()
    boundary = set()
    region.add(start)
    queue = deque()
    queue.appendleft(start)

    while len(queue) > 0:
        node = queue.pop()

        for neigh in get_neighbors(node):
            if not (0 <= neigh[0] < R and 0 <= neigh[1] < C) or G[neigh] != plant:
                boundary.add((node, neigh))
                continue

            if neigh not in region:
                queue.appendleft(neigh)
                region.add(neigh)
                visited.add(neigh)
    return len(boundary), len(region)

for r in range(R):
    for c in range(C):
        if (r,c) in visited:
            continue

        per, area = bfs((r,c))
        ans += per*area

print(ans)
