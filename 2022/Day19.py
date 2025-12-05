import re
from functools import cache
from collections import defaultdict
from math import ceil


def part_one(inp):
    ans = 1
    blueprints = []

    for line in inp:
        blueprint = []
        for cost in re.findall('(\d+)', line)[1:]:
            blueprint.append(int(cost))
        blueprint = (tuple([blueprint[0]]), tuple([blueprint[1]]), (blueprint[2], blueprint[3]), (blueprint[4], blueprint[5]))
        blueprints.append(blueprint)

    for i, bp in enumerate(blueprints[0:3], 1):
        # ore, clay, obs, geo
        bank = (0, 0, 0, 0)
        robots = (1, 0, 0, 0)
        start = (bank, robots, bp)

        max_ore = max(bp[0][0], bp[1][0], bp[2][0], bp[3][0])
        max_clay = bp[2][1]
        max_obs = bp[3][1]
        max_spend = [max_ore, max_clay, max_obs]

        ans *= evaluate(start, 32, max_spend)


    return ans

cache_ = {}

def evaluate(node, time_left, max_spend,):
    if time_left == 0:
        print(bank)
    global cache_
    bank, robots, bp = node
    if time_left == 0:
        return bank[-1]
    
    if node in cache_:
        return cache_[node]
    
    max_geodes = bank[3] + (robots[3] * time_left)
    
    for type in range(4):
        if type != 3 and robots[type] >= max_spend[type]:
            continue

        wait = 0
        for rtype, ramt in enumerate(bp[type]):
            if rtype == 1 and type == 3:
                rtype = 2

            if robots[rtype] == 0:
                break
            
            wait = max(wait, ceil((ramt - bank[rtype]) / robots[rtype]))
        else:
            new_time = time_left - wait - 1
            if new_time <= 0:
                continue

            new_robots = list(robots[:])
            new_bank = [bank[i] + new_robots[i]*(wait + 1) for i in range(len(bank))]
            for rtype, ramt in enumerate(bp[type]):
                if rtype == 1 and type == 3:
                    rtype = 2
                new_bank[rtype] -= ramt
            
            new_robots[type] += 1
            for i in range(3):
                new_bank[i] = min(new_bank[i], max_spend[i] * new_time)
                if robots[i] == max_spend[i]:
                    new_bank[i] = max_spend[i]

            #print(f'old: {node}, new: {(new_bank, new_robots)}, built: {type}')
            max_geodes = max(max_geodes, evaluate((tuple(new_bank), tuple(new_robots), bp), new_time, max_spend))
    
    cache_[node] = max_geodes
    return max_geodes

data = open('Day19input.txt').read().strip().splitlines()
print(part_one(data))