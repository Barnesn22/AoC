from collections import defaultdict, deque
with open('Day10\input.txt') as f:
    lines = defaultdict(lambda: 11)
    R = 0
    C = 0
    for r, line in enumerate(f.readlines()):
        R += 1
        for c, char in enumerate(line.strip()):
            C += 1
            lines[(r,c)] = int(char)

ans = 0
def get_neighbors(G, point):
    for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
        r, c = point[0] + dr, point[1] + dc
        if G[(r,c)] - G[point] == 1:
            yield point[0] + dr, point[1] + dc

def bfs(G, start):
    queue = deque()
    res = 0
    queue.appendleft(start)
    visited = set()
    visited.add(start)

    while len(queue) > 0:
        node = queue.pop()
        visited.add(node)

        if G[node] == 9:
            res += 1
            continue

        for neigh in get_neighbors(G, node):
            if neigh in visited: continue
            queue.append(neigh)
    
    return res
            

for r in range(R):
    for c in range(C):
        if lines[(r,c)] == 0:
            ans += (bfs(lines, (r,c)))
print(ans)