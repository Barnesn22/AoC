from collections import deque
from functools import cache

with open('Day21\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

key_coords = {'0': (3, 1),
              '1': (2, 0),
              '2': (2, 1),
              '3': (2, 2),
              '4': (1, 0),
              '5': (1, 1),
              '6': (1, 2),
              '7': (0, 0),
              '8': (0, 1),
              '9': (0, 2),
              'A': (3, 2)}

arrow_coords = {'^': (0, 1),
                '<': (1, 0),
                'v': (1, 1),
                '>': (1, 2),
                'A': (0, 2)}

def solve_keys(code):
    things = []
    start_key = 'A'
    for i in range(len(code)):
        next_key = code[i]
        dr = key_coords[next_key][0] - key_coords[start_key][0]
        dc = key_coords[next_key][1] - key_coords[start_key][1]
        
        rpath = ("^" if dr < 0 else "v")*abs(dr)
        cpath = ("<" if dc < 0 else ">")*abs(dc)

        paths = []
        if not (key_coords[start_key][0] + dr == 3 and key_coords[start_key][1] == 0):
            paths.append(rpath + cpath + 'A')
        if not (key_coords[start_key][0] == 3 and key_coords[start_key][1] + dc == 0):
            paths.append(cpath + rpath + 'A')

        things.append(paths)
        start_key = next_key
    
    return things

def direct_paths(key1, key2):
    dr = arrow_coords[key2][0] - arrow_coords[key1][0]
    dc = arrow_coords[key2][1] - arrow_coords[key1][1]
    
    rpath = ("^" if dr < 0 else "v")*abs(dr)
    cpath = ("<" if dc < 0 else ">")*abs(dc)

    paths = []
    if not (arrow_coords[key1][0] + dr == 0 and arrow_coords[key1][1] == 0):
        paths.append(rpath + cpath + 'A')
    if not (arrow_coords[key1][0] == 0 and arrow_coords[key1][1] + dc == 0):
        paths.append(cpath + rpath + 'A')

    return paths

@cache
def min_path(p1, p2, depth):
    if depth == 1:
        return min(len(path) for path in direct_paths(p1, p2))
    
    min_len = float('inf')
    for path in direct_paths(p1, p2):
        path_len = 0
        start_key = 'A'
        for i in range(len(path)):
            next_key = path[i]
            path_len += min_path(start_key, next_key, depth-1)
            start_key = next_key

        min_len = min(min_len, path_len)
    
    return min_len

ans = 0
for code in lines:
    total_len = 0
    for options in solve_keys(code):
        min_len = float('inf')
        for option in options:
            option_len = 0
            start_key = 'A'
            for i in range(len(option)):
                next_key = option[i]
                length = min_path(start_key, next_key, 25)
                option_len += length
                start_key = next_key
            
            min_len = min(min_len, option_len)

        total_len += min_len
    print(code, total_len)
    ans += total_len*int(code[:-1])

print(ans)