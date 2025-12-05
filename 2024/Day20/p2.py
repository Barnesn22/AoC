from collections import deque, defaultdict

with open('Day20\input.txt') as f:
    G = []
    path = set()
    for r, line in enumerate(f.readlines()):
        row = []
        for c, char in enumerate(line.replace('\n','')):
            row.append(char)
            if char == "S":
                start = (r,c)
            if char == "E":
                end = (r,c)
        G.append(row)
        
    R = len(G)
    C = len(G[0])
    

def get_neighbors(point):
    r, c = point
    for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
        yield (r+dr, c+dc)

path = {}
queue = deque()

path[start] = 0
queue.appendleft((start, 0))
start_skip = -100

while len(queue) > 0:
    node, d = queue.pop()
    if node == end:
        break
    
    for r, c in get_neighbors(node):
        if not (0 <= r < R and 0 <= c < C):
            continue

        if G[r][c] == "#" and abs(start_skip - d) > 1:
            continue
        if (r,c) in path:
            continue

        queue.appendleft(((r,c), d+1))
        path[(r,c)] = d+1

bfs = len(path)
ans = 0
cheats = defaultdict(int)

for point in path:
    if point == end:
        continue
    r, c = point
    d = path[point]
    for dr in range(-20, 21):
        for dc in range(abs(dr)-20, 20-abs(dr)+1):
            new_point = (r+dr, c+dc)
            if new_point not in path:
                continue

            old_dist = path[new_point]
            new_dist = path[point] + abs(dr) + abs(dc)
            cheats[old_dist - new_dist] += 1

i = 0
for key, val in sorted(cheats.items(), reverse=True):
    #print(key, val)
    if key >= 100:
        i += val
    else:
        break

print(i)