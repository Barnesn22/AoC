from collections import defaultdict
with open('Day06\input.txt') as f:
    G = defaultdict(lambda: "X")
    R = 0
    C = 0
    for r, line in enumerate(f.readlines()):
        R += 1
        for c, char in enumerate(line.strip()):
            C += 1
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

for n_r in range(R):
    for n_c in range(C):
        if (n_r, n_c) in visited:
            continue
        
        G[(n_r, n_c)] = "#"
        n_visited = set()
        node = start
        while G[node] != "X":
            n_visited.add(node)
            r, c = node
            dr, dc = dirs[dir]
            while G[(r+dr, c+dc)] == "#":
                dir += 1
                dir %= 4
                dr, dc = dirs[dir]

            r += dr
            c += dc
            node = (r,c)

