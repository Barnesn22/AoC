from helper import *
from collections import defaultdict
from queue import PriorityQueue

def part_one(inp):
    ans = 0
    map = {}
    start = (0,0)
    for y, line in enumerate(inp):
        for x, char in enumerate(line):
            map[(x,y)] = char
            if char == "S":
                start = (x,y)
                map[start] = "7"
    
    path = bfs(start, map)
    path_length = 1
    node = path[start]
    while node != start:
        node = path[node]
        path_length += 1

    return path_length / 2

def get_neighbors_here(point, map, check=True):
    if point not in map:
        return []
    pipe = map[point]
    if pipe == "|":
        neighbors = [(point[0], point[1]+1), (point[0], point[1]-1)]
    elif pipe == "-":
        neighbors = [(point[0]+1, point[1]), (point[0]-1, point[1])]
    elif pipe == "L":
        neighbors = [(point[0], point[1]-1), (point[0]+1, point[1])]
    elif pipe == "J":
        neighbors = [(point[0], point[1]-1), (point[0]-1, point[1])]
    elif pipe == "7": 
        neighbors = [(point[0], point[1]+1), (point[0]-1, point[1])]
    elif pipe == "F":
        neighbors = [(point[0], point[1]+1), (point[0]+1, point[1])]
    elif pipe == ".":
        neighbors = []
    else:
        neighbors = [(point[0], point[1]+1), (point[0]+1, point[1]), (point[0], point[1]-1), (point[0]-1, point[1])]
    
    return neighbors

def bfs(start, map):
    q = start
    visited = [start]
    parents = {}
    prev = start

    while len(q) > 0:
        v = q
        print("v: ")
        visited.append(v)

        for neighbor in get_neighbors_here(v, map):
            print(v, neighbor, prev)
            if neighbor != prev:
                if neighbor == start:
                    parents[neighbor] = v
                    return parents
                else:
                    if neighbor not in visited:
                        print('yay')
                        parents[neighbor] = v
                        q = neighbor
                        print(q)

            prev = v

def neighbors_again(point, path):
    n = get_neighbors(point, False)
    neighbors = []
    for neighbor in n:
        if neighbor in path and point in path:
            if path[neighbor] != point and path[point] != neighbor:
                neighbors.append(neighbor)
        else:
            neighbors.append(neighbor)

    return neighbors

def get_out(map, path):
    q = PriorityQueue()
    dist = {}
    prev = {}
    visited = set()

    for point in map:
        dist[point] = 10000000
        q.put((dist[point], point))
    dist[(0,0)] = 0

    while q.qsize() > 0:
        v = q.get()[1]
        visited.add(v)

        for neighbor in neighbors_again(v, path):
            if neighbor not in visited and neighbor in map:
                alt = dist[v] + 1
                if alt < dist[neighbor]:
                    prev[neighbor] = v
                    dist[neighbor] = alt
    
    return prev
                    

def part_two(inp):
    map = {}
    start = (0,0)

    for y, line in enumerate(inp):
        for x, char in enumerate(line):
            map[(x,y)] = char
            if char == "S":
                start = (x,y)
    
    path = bfs(start, map)
    print('a')
    
    num_in_loop = 0
    pairs = {'L': '7',
             'F': 'J'}
    for point in map:
        if point not in path:
            num_crossed = 0
            walk = point
            while walk[0] >= 0 and walk[1] >= 0:
                if walk in path and map[walk] not in ['S', 'F', 'L', 'J', '7']:
                    num_crossed += 1

                walk = (walk[0]-1, walk[1]-1)

            if num_crossed % 2 != 0:
                num_in_loop += 1
            

    return num_in_loop

data = open('Day10input.txt').read().strip().split('\n')
#print(part_one(data))
print(part_two(data))