from helper import *
from time import time

def part_one(inp):
    ans = 0
    graph = [list(row) for row in inp]

    for r, line in enumerate(graph):
        for c, char in enumerate(line):
            if char == "O":
                graph[r][c] = '.'
                new_r = r
                while new_r > 0 and graph[new_r-1][c] == '.':
                    new_r-=1
                
                graph[new_r][c] = 'O'
    
    num_rows = len(graph)
    for y, line in enumerate(graph):
        for char in line:
            if char == "O":
                ans += num_rows - y
    return ans

def run_cycle(movable, immovable, C, R):

    for dir in range(4):
        new_movable = set()
        new_immovable = set()

        for x in range(C):

            new_y = 0
            for y in range(R):
                if (x,y) in movable:
                    new_movable.add((R - 1 - new_y, x))
                    #new_graph[c][R - 1 - new_r] = "O"
                    new_y += 1

                elif (x,y) in immovable:
                    new_immovable.add((R - 1 - y, x))
                    #new_graph[c][R - 1 -r] = "#"
                    new_y = y + 1

                else:
                    continue
        movable = new_movable
        immovable = new_immovable

    return movable, immovable

def part_two(inp):
    ans = 0
    movable = set()
    immovable = set()
    for y, line in enumerate(inp):
        for x, char in enumerate(line):
            if char == "O":
                movable.add((x,y))
            elif char == "#":
                immovable.add((x,y))

    R = len(inp)
    C = len(inp[0])
    cycles = {}

    i = 0
    while i < 1000000000:
        key = tuple(movable)
        if key in cycles and i < 1000:
            loop_length = i - cycles[key]
            i += loop_length * ((1000000000 - i) // loop_length)
            print(loop_length)

        movable, immovable = run_cycle(movable, immovable, C, R)
        cycles[key] = i
        i += 1

    for rock in movable:
        ans += R - rock[1]

    return ans

data = open('gourd.txt').read().strip().split('\n')
print(part_two(data))