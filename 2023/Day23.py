from collections import deque, defaultdict
from time import time

def part_one(inp):
    X = len(inp[0])
    Y = len(inp)
    condensed = bfs((1,0), (X-2, Y-1), inp)
    ans = dfs((1,0), (X-2, Y-1), condensed, [])
    return ans

def get_neighbors(point, graph):
    neighbors = []
    x,y = point
    for dir in [(1,0), (0,1), (0,-1), (-1, 0)]:
        if not 0 <= x+dir[0] < len(graph[0]) or not 0 <= y+dir[1] < len(graph):
            continue
        n = (x+dir[0], y+dir[1])
        char = graph[n[1]][n[0]]
        if char == "#":
            continue
        neighbors.append(n)
    return neighbors

def bfs(start, end, graph):
    condensed = defaultdict(list)

    visited = set()
    q = deque()
    q.appendleft((start, 0, start))
    visited.add((start, start))

    while len(q) > 0:
        node, d, last_split = q.pop()
        neighbors = get_neighbors(node, graph)
        if len(neighbors) > 2 or node == end:
            condensed[last_split].append((node, d))
            d = 0
            last_split = node
        for neigh in get_neighbors(node, graph):
            if (neigh, last_split) not in visited and neigh != last_split:
                q.appendleft((neigh, d+1, last_split))
                visited.add((neigh, last_split))

    return condensed
        
def dfs(node, target, m, p):
    seen = set()
    q = []
    q.append((node, target, m, p, 0))
    dist = 0
    while q:
        point, end, graph, path, d = q[-1]
        q.pop()
        if point == end:
            dist = max(dist, d)
        seen.add(point)

        for neigh, distance in m[point]:
            if neigh not in seen:
                q.append((neigh, end, graph, path + [neigh], d + distance))

    return dist
    
data = open('Day23input.txt').read().strip().splitlines()
t1 = time()
print(part_one(data))
print(time() - t1)