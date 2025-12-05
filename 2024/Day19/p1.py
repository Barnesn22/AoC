from collections import defaultdict
from sys import setrecursionlimit
setrecursionlimit(999999)

with open('Day19\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())
    
towels = lines[0].split(', ')

ans = 0
def dfs(cur_towel, goal, cache):
    if cur_towel in cache:
        return cache[cur_towel]
    
    if cur_towel == goal:
        cache[cur_towel] = True
        return True
    if len(cur_towel) > len(goal):
        cache[cur_towel] = False
        return False
    
    
    for i in towels:
        if dfs(cur_towel+i, goal, cache):
            cache[cur_towel] = True
            return True
    
    cache[cur_towel] = False
    return False

for towel in lines[2:]:
    cache = {}
    ans += dfs('', towel.strip(), cache)

print(ans)