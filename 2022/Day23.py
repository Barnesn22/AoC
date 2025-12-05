from collections import defaultdict

def part_one(inp):
    ans = 0
    elves = set()
    for y, line in enumerate(inp):
        for x, char in enumerate(line):
            if char == "#":
                elves.add((x,y))
    
    run = True
    while run:
        propositions = defaultdict(list)

        for elf in elves:
            found_pos = False

            for dx in range(-1, elf[0] + 2):
                if (elf[0]+dx, elf[1]-1) in propositions:
                    propositions[(elf[0]+dx, elf[1]-y)].append(elf)
                    found_pos = True
                    break
            
            if found_pos:
                break

            for dx in range(-1, elf[0] + 2):
                if (elf[0]+dx, elf[1]+2) in propositions:
                    propositions[(elf[0]+dx, elf[1]-y)].append(elf)
                    found_pos = True
                    break

            if found_pos:
                break

            for dy in range(-1, elf[1] + 2):
                if (elf[0]+1, elf[1]+dy) in propositions:
                    propositions[(elf[0], elf[1]+dy)].append(elf)
                    found_pos = True
                    break
            
            if found_pos:
                break

            for dy in range(-1, elf[1] + 2):
                if (elf[0]-1, elf[1]+dy) in propositions:
                    propositions[(elf[0], elf[1]+dy)].append(elf)
                    found_pos = True
                    break
        
        new_elves = set()
        for prop in propositions:
            if len(propositions[prop]) > 1:
                for elf in propositions[prop]:
                    new_elves.add(elf)
            
            elif len(propositions[prop]) == 1:
                new_elves.add(prop)
        
        if new_elves == elves:
            run = False
            continue

        elves = new_elves
    
    max_x = max(elves, key=lambda x: x[0])
    min_x = min(elves, key=lambda x: x[0])

    max_y = max(elves, key=lambda x: x[1])
    min_y = min(elves, key=lambda x: x[1])

    total = (max_x - min_x) * (max_y - min_y)
    ans = total - len(elves)

    return ans

data = open('Day23input.txt').read().strip().split('\n')
print(part_one(data))
