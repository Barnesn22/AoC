from helper import *

def extrapolate(line):
    if all(y==0 for y in line):
        return 0
    else:
        diff = [line[i+1] - line[i] for i in range(len(line)-1)]
        add = extrapolate(diff)
        return line[0] - add

def part_one(inp):
    ans = 0
    for line in inp:
        nums = [int(x) for x in line.split()]
        ans += extrapolate(nums)
    return ans

data = open('Day9input.txt').read().strip().split('\n')
print(part_one(data))