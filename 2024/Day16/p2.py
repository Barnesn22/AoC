from queue import PriorityQueue
from collections import Counter, deque

with open('Day16\input.txt') as f:
    G = []

    for r, line in enumerate(f.readlines()):
        row = []
        for c, char in enumerate(line.strip()):
            row.append(char)
            if char == "E":
                end = (r,c)
            elif char not in "#.":
                start = (r,c)
        G.append(row)

    R = len(G)
    C = len(G[0])

def get_neighbors(node, d):
    r, c = node
    dr, dc = dirs[d]
    yield ((r+dr, c+dc), d, 1)

    for i, (dr, dc) in enumerate(dirs):
        if (dr, dc) == dirs[d]:
            continue
        yield((r, c), i, 1000)
        

dirs = [(1,0), (0, -1), (-1, 0), (0,1)]
d = 3
queue = PriorityQueue()
queue.put((0, start, d))
dist = [[[float('inf') for d in range(4)] for r in range(R)] for c in range(C)]
dist[start[0]][start[1]][d] = 0
visited = set()
visited.add((start, d))
parents = [[0 for r in range(R)] for c in range(C)]

while not queue.empty():
    d, node, dir = queue.get()

    for (nr, nc), ndir, cost in get_neighbors(node, dir):
        if ((nr, nc), ndir) in visited or G[nr][nc] == "#":
            continue

        if d+cost < dist[nr][nc][ndir]:
            dist[nr][nc][ndir] = d+cost
            queue.put((d+cost, (nr, nc), ndir))
            visited.add(((nr, nc), ndir))
            parents[nr][nc] = (node[0], node[1], dir)


def neighs(node, d):
    r, c = node
    dr, dc = dirs[d]
    yield ((r-dr, c-dc), d, 1)

    for i, (dr, dc) in enumerate(dirs):
        if (dr, dc) == dirs[d]:
            continue
        yield((r, c), i, 1000)

tiles = set()
cur = end
queue = deque()
queue.appendleft((cur, 2))
while len(queue) > 0:
    node, dir = queue.pop()
    tiles.add(node)

    for neigh, ndir, cost in neighs(node, dir):
        nr, nc = neigh
        if dist[nr][nc][ndir] + cost == dist[node[0]][node[1]][dir]:
            queue.appendleft((neigh, ndir))
    
print(len(tiles))
