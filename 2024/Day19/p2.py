

with open('Day19\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())
    
towels = lines[0].split(', ')

def dfs(cur_towel, goal, cache):
    if cur_towel in cache:
        return cache[cur_towel]
    
    res = 0
    if cur_towel == goal:
        cache[cur_towel] = 1
        return 1
    if len(cur_towel) > len(goal):
        cache[cur_towel] = 0
        return 0
    
    for towel in towels:
        if goal[len(cur_towel):].startswith(towel):
            res += dfs(cur_towel + towel, goal, cache)
    
    cache[cur_towel] = res
    return res

ans = 0
for towel in lines[2:]:
    cache = {}
    ans += dfs('', towel.strip(), cache)

print(ans)