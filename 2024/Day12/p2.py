from collections import deque, defaultdict

with open('Day12\input.txt') as f:
    G = defaultdict(lambda: '.')
    R = 0
    C = 0
    for r, line in enumerate(f.readlines()):
        R += 1
        for c, char in enumerate(line.strip()):
            if R == 1:
                C += 1
            G[(r,c)] = char
    
p1 = 0
p2 = 0
visited = set()

def get_neighbors(node):
    r, c = node
    for dr, dc in [(0,1), (0,-1), (-1, 0), (1, 0)]:
        rr = dr + r
        cc = dc + c
        yield (rr, cc)

def bfs(start):
    plant = G[start]
    region = set()
    boundary = set()
    edges = defaultdict(list)
    region.add(start)
    queue = deque()
    queue.appendleft(start)

    while len(queue) > 0:
        node = queue.pop()

        for neigh in get_neighbors(node):
            if not (0 <= neigh[0] < R and 0 <= neigh[1] < C) or G[neigh] != plant:
                boundary.add((node, neigh))
                dr, dc = (neigh[0] - node[0], neigh[1] - node[1])
                d = abs(dc) # 0: traveling vert, 1: horiz
                edges[node].append((node[d], (dr, dc)))
                continue

            if neigh not in region:
                queue.appendleft(neigh)
                region.add(neigh)
                visited.add(neigh)

    
    return region, boundary, edges



for r in range(R):
    for c in range(C):
        if (r,c) in visited:
            continue
        
        region, boundary, edges = bfs((r,c))
        area = len(region)
        sides = len(boundary)
        thing = set()
        for point in region:
            thing.add(point)
            for neigh in get_neighbors(point):
                if neigh not in region or neigh in thing:
                    continue

                for edge in edges[point]:
                    if edge in edges[neigh]:
                        sides -= 1

        p1 += len(boundary)*area
        p2 += sides*area

print(p1, p2)