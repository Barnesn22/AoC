from collections import defaultdict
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

ans = 0
for update in updates:
    good = True
    for a in range(len(update)):
        for b in range(a+1, len(update)):
            if update[a] in pairs[update[b]]:
                good = False
                break
        
        if not good:
            break
    
    if good:
        ans += update[len(update)//2]

print(ans)