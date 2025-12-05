from collections import defaultdict
lines = open('04/input.txt').read().strip().split('\n')

G = defaultdict(str)
for y, line in enumerate(lines):
    for x, char in enumerate(line):
        G[(x,y)] = char

res = 0
run = True
while run:
    run = False
    for y in range(len(lines)):
        for x in range(len(lines[0])):
            rolls = 0
            if G[(x,y)] == "@":
                for dx in [-1, 0, 1]:
                    for dy in [-1, 0, 1]:
                        if (dx, dy) == (0, 0):
                            continue
                        neighbor = (x+dx, y+dy)
                        if G[neighbor] == "@":
                            rolls += 1
            
                if rolls < 4:
                    G[(x,y)] = '.'
                    run = True
                    res += 1

print(res)
