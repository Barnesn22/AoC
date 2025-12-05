data = open('Day7input.txt').read().strip().splitlines()

bags = {}
for line in data:
    line = line.replace(' bags', '').replace(' bag', '')
    bag, contains = line.split(' contain ')
    if contains.startswith('no'):
        bags[bag] = []
        continue
    val = []
    for b in contains.split(', '):
        num = int(b[0])
        contained_bag = b[2:].replace('.', '')
        val.append((num, contained_bag))
    bags[bag] = val

def contains_gold(bag, bags):
    for b in bags[bag]:
        if b[1] == 'shiny gold' or contains_gold(b[1], bags):
            return True
    return False
        
ans = 0
for bag in bags:
    if contains_gold(bag, bags):
        ans += 1
print(ans)

def get_contains(bag, bags):
    contains = 0
    for b in bags[bag]:
        contains += b[0] + b[0]*get_contains(b[1], bags)
    return contains

print(get_contains('shiny gold', bags))