from functools import cache
from time import time

t0 = time()

with open('Day11\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

ans = 0
stones = [int(i) for i in lines[0].split()]

@cache
def num_stones(stone, steps_remaining):
    if steps_remaining == 0:
        return 1
    
    if stone == 0:
        return num_stones(1, steps_remaining - 1)
    
    s = str(stone)
    num_digits = len(s)
    if num_digits % 2 == 0:
        return num_stones(int(s[num_digits//2:]), steps_remaining - 1) + num_stones(int(s[:num_digits//2]), steps_remaining - 1)
    
    else:
        return num_stones(stone*2024, steps_remaining - 1)

ans = 0

for stone in stones:
    ans += num_stones(stone, 75)

print(time() - t0)