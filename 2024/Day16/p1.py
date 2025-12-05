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

    for d, (dr, dc) in enumerate(dirs):
        yield((r+dr, c+dc), d, 1001)
        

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

    if node == end:
        print(d)
        break

    for (nr, nc), ndir, cost in get_neighbors(node, dir):
        if ((nr, nc), ndir) in visited or G[nr][nc] == "#":
            continue

        if d+cost < dist[nr][nc][ndir]:
            dist[nr][nc][ndir] = d+cost
            queue.put((d+cost, (nr, nc), ndir))
            visited.add(((nr, nc), ndir))
            parents[nr][nc] = (node[0], node[1], dir)


def neighs(node):
    r, c = node
    for dr, dc in [(1,0), (0, -1), (-1, 0), (0,1)]:
        yield (r+dr, c+dc)

tiles = set()
cur = end
queue = deque()
queue.appendleft(cur)
while len(queue) > 0:
    node = queue.pop()
    tiles.add(node)

    c = Counter()
    for neigh in neighs(node):
        c.update(dist[neigh[0]][neigh[1]])

    for neigh in neighs(node):
        if min(c) in dist[neigh[0]][neigh[1]] and neigh not in tiles:
            queue.appendleft(neigh)
    
print(len(tiles))
    