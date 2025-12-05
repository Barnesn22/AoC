from time import time

t1 = time()

def part_one(inp):
    s = 0
    for line in inp:
        val = ''
        for char in line:
            if char.isdigit():
                val += char
                break
    
        for char in line[::-1]:
            if char.isdigit():
                val += char
                break

        s += int(''.join(val))
    
    return s
            
def part_two(inp):
    s = 0
    words = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
    words_to_num = {'zero': '0',
                    'one': '1',
                    'two': '2',
                    'three': '3',
                    'four': '4',
                    'five': '5',
                    'six': '6',
                    'seven': '7',
                    'eight': '8',
                    'nine': '9'}
    all_nums = words + [str(i) for i in [0,1,2,3,4,5,6,7,8,9]]

    for line in inp:
        first = ''
        first_instance = []
        for num in all_nums:
            if line.find(num) != -1:
                first_instance.append((num, line.find(num)))
        
        first = min(first_instance, key=lambda x: (x[1], x[0]))[0]
        if first in words:
            first = words_to_num[first]

        second = ''
        last_instance = []
        for num in all_nums:
            try:
                index = line.rindex(num)
            except:
                continue
            last_instance.append((num, index))
        
        second = max(last_instance, key=lambda x: (x[1], x[0]))[0]
        if second in words:
            second = words_to_num[second]

        s += int(first+second)
    return s
data = open('Day1input.txt').read().strip().split('\n')

with open('Day1input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line)

print(part_one(data))
print(part_one(lines))