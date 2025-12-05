from helper import *
from queue import PriorityQueue
from collections import defaultdict, deque
from functools import cache

def part_one(inp):
    ans = 0
    bricks = PriorityQueue()
    for i, line in enumerate(inp):
        start, end = line.split('~')
        start = [int(i) for i in start.split(',')]
        end = [int(i) for i in end.split(',')]

        if sum(start) > sum(end):
            bricks.put((end[2], (end, start)))
        else:
            bricks.put((start[2], (start, end)))

    heights = defaultdict(list)
    xy_heights = defaultdict(int)
    floor = set()
    while bricks.qsize() > 0:
        brick = bricks.get()[1]
        new_height = max([xy_heights[(x,y)] for x in range(brick[0][0], brick[1][0]+1) for y in range(brick[0][1], brick[1][1]+1)]) + 1
        brick = tuple(((i[0], i[1], new_height + x*(brick[1][2]-brick[0][2])) for x,i in enumerate(brick)))
        for x in range(brick[0][0], brick[1][0]+1):
            for y in range(brick[0][1], brick[1][1]+1):
                xy_heights[(x,y)] = brick[1][2]
        
        floor.add(tuple(tuple(i) for i in brick))

        for z in range(brick[0][2], brick[1][2] + 1):
            heights[z].append(brick)

    for b in floor:
        safe = True
        for brick in heights[b[1][2] + 1]:
            next_pos = list(list(i) for i in brick)
            next_pos[0][2] -= 1
            next_pos[1][2] -= 1
            if next_pos[0][2] < 1:
                continue
            if not any(intersects(thing, tuple(tuple(i) for i in next_pos)) for thing in heights[next_pos[0][2]] if thing not in [b, brick]):
                safe = False
                break

            if not safe:
                break

        if safe:
            ans += 1

    return ans

def intersects(brick1, brick2):
    for coord in range(3):
        min_of_max = min(brick1[1][coord], brick2[1][coord])
        max_of_min = max(brick1[0][coord], brick2[0][coord])
        if min_of_max < max_of_min:
            return False
    return True

def part_two(inp):
    ans = 0
    bricks = PriorityQueue()
    for line in inp:
        start, end = line.split('~')
        start = [int(i) for i in start.split(',')]
        end = [int(i) for i in end.split(',')]

        if sum(start) > sum(end):
            bricks.put((end[2], (end, start)))
        else:
            bricks.put((start[2], (start, end)))

    heights = defaultdict(list)
    xy_heights = defaultdict(int)
    floor = set()
    while bricks.qsize() > 0:
        brick = bricks.get()[1]
        new_height = max([xy_heights[(x,y)] for x in range(brick[0][0], brick[1][0]+1) for y in range(brick[0][1], brick[1][1]+1)]) + 1
        brick = tuple(((i[0], i[1], new_height + x*(brick[1][2]-brick[0][2])) for x,i in enumerate(brick)))
        for x in range(brick[0][0], brick[1][0]+1):
            for y in range(brick[0][1], brick[1][1]+1):
                xy_heights[(x,y)] = brick[1][2]

        floor.add(tuple(tuple(i) for i in brick))

        for z in range(brick[0][2], brick[1][2] + 1):
            heights[z].append(brick)

    for brick in floor:
        ans += get_destruction(brick, floor, heights)

    return ans

def get_destruction(brick, floor, heights):
    q = deque()
    q.appendleft(brick)
    fallen = set()
    fallen.add(brick)

    while len(q) > 0:
        b = q.pop()
        for br in heights[b[1][2] + 1]:
            next_pos = list(list(i) for i in br)
            next_pos[0][2] -= 1
            next_pos[1][2] -= 1
            if next_pos[0][2] < 1 or br in fallen:
                continue
            if not any(intersects(thing, tuple(tuple(i) for i in next_pos)) for thing in heights[next_pos[0][2]] if thing not in [b, br] and thing not in fallen):
                q.appendleft(br)
                fallen.add(br)

    return len(fallen) - 1
        


data = open("Day22input.txt").read().strip().splitlines()
print(part_one(data))
print(part_two(data))