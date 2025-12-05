from helper import *
from collections import deque, defaultdict

def part_one(inp):
    ans = 0
    rocks = set()
    for y, line in enumerate(inp):
        for x, char in enumerate(line):
            if char == "S":
                start = (x,y)
            if char == "#":
                rocks.add((x,y))

    q = set()
    q.add(start)

    for steps in range(64):
        new_q = set()
        for node in q:
            for neigh in get_neighbors(node, False):
                if neigh not in rocks:
                    new_q.add(neigh)
        q = new_q
    
    ans = len(q)
    return ans

def part_two(inp):
    ans = 0
    rocks = set()
    X = len(inp[0])
    Y = len(inp)
    for y, line in enumerate(inp):
        for x, char in enumerate(line):
            if char == "S":
                start = (x,y)
            if char == "#":
                rocks.add((x,y))

    massive_cock = 26501365 // 131
    
    num_in_start_parity = get_fucked((0,0), 0, rocks, X, Y, X+Y)
    num_in_other_parity = get_fucked((0,0), 1, rocks, X, Y, X+Y)
    num_of_start_parity = (massive_cock - 1) ** 2
    num_of_other_parity = (massive_cock) ** 2
    ans += num_in_other_parity * num_of_other_parity + num_in_start_parity * num_of_start_parity

    for enter in [(0, 0), (0, Y-1), (X-1, Y-1), (X-1, 0)]:
        big_tri = get_fucked(enter, 0, rocks, X, Y, 1.5*(X-1))
        small_tri = get_fucked(enter, 1, rocks, X, Y, (X//2)-1)
        ans += (massive_cock-1) * big_tri
        ans += massive_cock * small_tri
    
    for enter in [(0, Y//2), ((X)//2, (Y)), (X, Y//2), (X//2, 0)]:
        big_pointy = get_fucked(enter, 0, rocks, X, Y, Y-1)
        ans += big_pointy
    
    print(ans == 610321885082978)
    return ans

def get_fucked(start, parity, rocks, X, Y, max_d):
    num_in_thingy = 0
    q = set()
    q.add(start)
    seen = set()
    seen.add(start)
    step = 0
    while q and step < max_d+1:
        new_q = set()
        for node in q:
            if (step+parity) % 2 != 0:
                num_in_thingy += 1

            for neigh in get_neighbors(node, False):
                if neigh not in rocks and 0 <= neigh[0] < X and 0 <= neigh[1] < Y and neigh not in seen:
                    new_q.add(neigh)
                    seen.add(neigh)
        step += 1
        q = new_q
    
    return num_in_thingy

data = open('Day21input.txt').read().strip().splitlines()
#print(part_one(data))
print(part_two(data))