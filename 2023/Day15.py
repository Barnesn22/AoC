from helper import *

def part_one(inp):
    ans = 0
    for key in inp[0].split(','):
        val = 0
        for char in key:
            val += ord(char)
            val *= 17
            val %= 256
        ans += val
    return ans

def part_two(inp):
    ans = 0
    boxes = {i: [] for i in range(256)}
    for key in inp[0].split(','):
        if "=" in key:
            index = 0
            found = False
            for char in key.split('=')[0]:
                index += ord(char)
                index *= 17
                index %= 256

            name, val = key.split('=')
            for i, lens in enumerate(boxes[index]):
                if lens[0] == name:
                    boxes[index][i] = (lens[0], int(val))
                    found = True

            if not found:
                boxes[index].append((name, int(val)))


        elif "-" in key:
            index = 0
            for char in key.split('-')[0]:
                index += ord(char)
                index *= 17
                index %= 256
            
            for lens in boxes[index]:
                if lens[0] == key.split('-')[0]:
                    boxes[index].remove(lens)
                    break
            
            
    
    for box in boxes:
        for i, lens in enumerate(boxes[box]):
            focal_length = lens[1]
            focus_power = (box + 1) * (i + 1) * focal_length
            ans += focus_power

    return ans

data = open('Day15input.txt').read().strip().split('\n')
print(part_one(data))
print(part_two(data))