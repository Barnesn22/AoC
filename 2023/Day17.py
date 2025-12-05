from collections import deque, defaultdict
from queue import PriorityQueue

def part_one(inp):
    ans = 0
    X = len(inp[0])
    Y = len(inp)
    graph = [[int(i) for i in line] for line in inp]
    # x, y, dx, dy, current streak
    start = (0, 0, 0, 1, 0)
    end = (X-1, Y-1)
    distances = djikstra(start, end, graph)
    print(distances[()])
    d = []
    for key in distances:
        if key[:2] == end:
            d.append(distances[key])
    return min(d)

def def_value():
    return 1000000

def djikstra(start, end, graph):
    distances = defaultdict(def_value)
    prev = {}
    visited = set()
    q = PriorityQueue()
    distances[start] = 0
    start2 = (0,0,1,0,0)
    distances[start2] = 0
    q.put((0, start2))
    q.put((0, start))

    while q.qsize() > 0:
        node = q.get()[1]
        for neigh in get_neighbors(node, graph):
            if 0 <= neigh[0] < len(graph[0]) and 0 <= neigh[1] < len(graph) and neigh not in visited:
                alt = distances[node] + int(graph[neigh[1]][neigh[0]])
                if alt < distances[neigh]:
                    distances[neigh] = alt
                    prev[neigh] = node

                q.put((distances[neigh], neigh))
                visited.add(neigh)

    return distances


def add_dir(node):
    x, y, dx, dy, s = node
    return (x+dx, y+dy, dx, dy, s+1)

def get_neighbors(node, graph):
    x, y, dx, dy, s = node
    if s < 4:
        return [add_dir(node)]
    
    neighbors = [add_dir((x, y, -dy, -dx, 0)), add_dir((x, y, dy, dx, 0))]
    if s < 10:
        neighbors.append(add_dir(node))
    return neighbors

def part_two(inp):
    ans = 0

    return ans

data = open('message.txt').read().strip().split('\n')
print(part_one(data))
print(part_two(data))