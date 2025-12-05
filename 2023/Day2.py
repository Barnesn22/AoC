def part_one(inp):
    ans = 0
    for line in inp:
        max_of_color = {'red': 0,
                        'green': 0,
                        'blue': 0}
        id = int(line.split(':')[0].split(' ')[1])
        pulls = line.split(': ')[1].split('; ')

        for pull in pulls:
            for unique in pull.split(', '):
                num_pulled, color = unique.split(' ')
                num_pulled = int(num_pulled)
                max_of_color[color] = max(max_of_color[color], num_pulled)
        
        if max_of_color['red'] <= 12 and max_of_color['green'] <= 13 and max_of_color['blue'] <= 14:
            ans += id
        
    return ans

def part_two(inp):
    ans = 0
    for line in inp:
        max_of_color = {'red': 0,
                        'green': 0,
                        'blue': 0}
        
        pulls = line.split(': ')[1].split('; ')
        for pull in pulls:
            for unique in pull.split(', '):
                num_pulled, color = unique.split(' ')
                num_pulled = int(num_pulled)
                max_of_color[color] = max(max_of_color[color], num_pulled)
        
        
        product = 1
        for num in max_of_color.values():
            product *= num
        
        ans += product
        
    return ans

data = open('Day2input.txt').read().strip().split('\n')

print(part_one(data))
print(part_two(data))