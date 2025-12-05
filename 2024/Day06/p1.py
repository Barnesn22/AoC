from collections import defaultdict
with open('Day06\input.txt') as f:
    G = defaultdict(lambda: "X")
    for r, line in enumerate(f.readlines()):
        for c, char in enumerate(line.strip()):
            if char == '^':
                dir = 0
                start = (r,c)
            
            G[(r,c)] = char

dirs = [(-1,0), (0, 1), (1, 0), (0, -1)]
visited = set()
node = start
while G[node] != "X":
    visited.add(node)
    r, c = node
    dr, dc = dirs[dir]
    while G[(r+dr, c+dc)] == "#":
        dir += 1
        dir %= 4
        dr, dc = dirs[dir]

    r += dr
    c += dc
    node = (r,c)

print(len(visited))