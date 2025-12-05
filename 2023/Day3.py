def part_one(inp):
    ans = 0
    nums = []
    cache = set()
    for y, line in enumerate(inp):
        for x, char in enumerate(line):
            if char.isdigit() or char == '.':
                continue

            else:
                neighbors = get_neighbors((x,y))
                for neighbor in neighbors:
                    num = ''
                    next_point = (neighbor[0], neighbor[1])
                    next_char = inp[next_point[1]][next_point[0]]
                    if not next_char.isdigit():
                        continue

                    while next_char.isdigit() and next_point not in cache:
                        cache.add(next_point)
                        num = next_char + num
                        next_point = (next_point[0] - 1, next_point[1])
                        if next_point[0] < 0:
                            break
                        next_char = inp[next_point[1]][next_point[0]]
                    
                    next_point = (neighbor[0] + 1, neighbor[1])
                    next_char = inp[next_point[1]][next_point[0]]

                    while next_char.isdigit() and next_point not in cache:
                        cache.add(next_point)
                        num += next_char
                        next_point = (next_point[0] + 1, next_point[1])
                        if next_point[0] >= len(line):
                            break
                        next_char = inp[next_point[1]][next_point[0]]

                    if num != '':
                        nums.append(int(num))
    
    ans = sum(nums)
    return ans

def part_two(inp):
    ans = 0
    cache = set()
    for y, line in enumerate(inp):
            for x, char in enumerate(line):
                if char == '*':
                    neighboring_nums = []
                    neighbors = get_neighbors((x,y))

                    for neighbor in neighbors:
                        num = ''
                        next_point = (neighbor[0], neighbor[1])
                        next_char = inp[next_point[1]][next_point[0]]
                        if not next_char.isdigit():
                            continue

                        while next_char.isdigit() and next_point not in cache:
                            cache.add(next_point)
                            num = next_char + num
                            next_point = (next_point[0] - 1, next_point[1])
                            if next_point[0] < 0:
                                break
                            next_char = inp[next_point[1]][next_point[0]]
                        
                        next_point = (neighbor[0] + 1, neighbor[1])
                        next_char = inp[next_point[1]][next_point[0]]

                        while next_char.isdigit() and next_point not in cache:
                            cache.add(next_point)
                            num += next_char
                            next_point = (next_point[0] + 1, next_point[1])
                            if next_point[0] >= len(line):
                                break
                            next_char = inp[next_point[1]][next_point[0]]

                        if num != '':
                            neighboring_nums.append(int(num))
                    
                    if len(neighboring_nums) == 2:
                        ans += neighboring_nums[0] * neighboring_nums[1]
    return ans




def get_neighbors(point):
    neighbors = []
    for x in range(point[0]-1, point[0] + 2):
        for y in range(point[1] - 1, point[1] + 2):
            if (x,y) != point:
                neighbors.append((x,y))

    return neighbors

data = open('Day3input.txt').read().strip().split('\n')
print(part_one(data))
print(part_two(data))
