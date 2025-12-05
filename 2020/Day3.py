
data = open('Day3input.txt').read().strip().splitlines()


ans = 1
for slope in [(1,1), (3,1), (5,1), (7,1), (1,2)]:
    num_trees = 0
    y = 0
    x = 0
    while y < len(data)-1:
        x += slope[0]
        x %= len(data[0])
        y += slope[1]
        if data[y][x] == '#':
            num_trees += 1
    
    ans *= num_trees

print(ans)