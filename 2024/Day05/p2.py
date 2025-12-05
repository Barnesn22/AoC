from collections import defaultdict
from functools import cmp_to_key
with open('Day05\input.txt') as f:
    pairs = defaultdict(set)
    lines = f.readlines()
    i=0
    while i < len(lines):
        if lines[i] == "\n":
            i += 1
            break
        pair = [int(x) for x in lines[i].strip().split('|')]
        pairs[pair[0]].add(pair[1])
        i += 1
    updates = []    
    while i < len(lines):
        updates.append([int(x) for x in lines[i].strip().split(',')])
        i += 1

def sort_update(update):
    res = []
    num_loops = len(update)
    copy = [i for i in update]
    for a in range(num_loops):
        cur_min = copy[0]
        for page in copy[1:]:
            if cur_min in pairs[page]:
                cur_min = page
        
        res.append(cur_min)
        copy.remove(cur_min)
    
    return res


ans = 0
for update in updates:
    sorted_update = sort_update(update)
    sorted_pages = sorted(
            update, key=cmp_to_key(lambda a, b: -1 if b in pairs[a] else 1)
        )
    if sorted_pages == update:
        continue

    ans += sorted_pages[len(update)//2]

print(ans)