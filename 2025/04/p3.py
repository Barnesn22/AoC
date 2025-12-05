from collections import defaultdict
lines = open('04/input.txt').read().strip().split('\n')

G = set()
for y, line in enumerate(lines):
    for x, char in enumerate(line):
        if char == "@":
            G.add((x,y))

def get_vectors():
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if (dx, dy) == (0, 0):
                continue
            yield (dx, dy)

def get_neighbors(x,y, vectors):
    for dx, dy in vectors:
        yield (x+dx, y+dy)

res = 0
run = True
VECTORS = get_vectors()
while True:
    new_G = G.copy()
    for (x,y) in G:
        rolls = 0
        for neighbor in get_neighbors(x,y,VECTORS):
            if neighbor in G:
                rolls += 1
        
        if rolls < 4:
            new_G.remove((x,y))
            res += 1

    if len(G) == len(new_G):
        break
    G = new_G

print(res)
