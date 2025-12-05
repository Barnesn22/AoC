from helper import *

def part_one(inp):
    ans = 0
    maps = inp.split('\n\n')
    for map in maps:
        map = map.split('\n')
        rocks = set()
        for y, line in enumerate(map):
            for x, char in enumerate(line):
                if char == "#":
                    rocks.add((x,y))
        
        for col in range(len(map[0])-1):
            flipper = col+.5
            mirror = True
            max_distance = min(col+1, len(map[0]) - col-1)
            for rock in rocks:
                if abs(rock[0] - flipper) < max_distance:
                    if (flipper + flipper - rock[0], rock[1]) not in rocks:
                        mirror = False
                        break
            
            if mirror:
                ans += col + 1
                break
        
        if not mirror:
            for row in range(len(map)):
                flipper = row + .5
                mirror = True
                max_distance = min(row + 1, len(map) - row-1)
                for rock in rocks:
                    if abs(rock[1] - flipper) < max_distance:
                        if (rock[0], int(flipper + flipper - rock[1])) not in rocks:
                            mirror = False
                            break
            
                if mirror:
                    ans += 100*(row + 1)
                    break

    return ans

def part_two(inp):
    ans = 0
    maps = inp.split('\n\n')
    for map in maps:
        map = map.split('\n')
        rocks = set()
        for y, line in enumerate(map):
            for x, char in enumerate(line):
                if char == "#":
                    rocks.add((x,y))
        
        for col in range(len(map[0])-1):
            smudge_counter = 0
            flipper = col+.5
            mirror = True
            max_distance = min(col+1, len(map[0]) - col-1)
            for rock in rocks:
                if abs(rock[0] - flipper) < max_distance:
                    if (flipper + flipper - rock[0], rock[1]) not in rocks:
                        smudge_counter += 1
                        if smudge_counter == 2:
                            mirror = False
                            break
                        
            if smudge_counter == 0:
                mirror = False

            if mirror:
                ans += col + 1
                break
        
        if not mirror:
            for row in range(len(map)):
                smudge_counter = 0
                flipper = row + .5
                mirror = True
                max_distance = min(row + 1, len(map) - row-1)
                for rock in rocks:
                    if abs(rock[1] - flipper) < max_distance:
                        if (rock[0], int(flipper + flipper - rock[1])) not in rocks:
                            smudge_counter += 1
                            if smudge_counter == 2:
                                mirror = False
                                break
                
                if smudge_counter == 0:
                    mirror = False
            
                if mirror:
                    ans += 100*(row + 1)
                    break

    return ans

data = open('Day13input.txt').read().strip()
#print(part_one(data))
print(part_two(data))