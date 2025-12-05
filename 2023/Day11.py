from helper import *

def part_one(inp):
    ans = 0
    galaxies = set()
    empty_cols = set()
    for col in range(len(inp[0])):
        if all([inp[row][col] == "." for row in range(len(inp))]):
            empty_cols.add(col)
    
    empty_rows = set()
    for i, row in enumerate(inp):
        if all(char == "." for char in row):
            empty_rows.add(i)

    add_y = 0
    for y, line in enumerate(inp):
        add_x = 0
        if y in empty_rows:
            add_y += 999999

        for x, char in enumerate(line):
            if x in empty_cols:
                add_x += 999999
            
            if char == "#":
                galaxies.add((x + add_x, y + add_y))

    visited = set()
    for galaxy in galaxies:
        visited.add(galaxy)
        for g in galaxies:
            if g not in visited:
                ans += abs(galaxy[0] - g[0]) + abs(galaxy[1] - g[1])

    return ans

data = open('Day11input.txt').read().strip().split('\n')
print(part_one(data))